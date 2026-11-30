"""Inbound Applink callbacks.

The HTTP handler acks first. Work runs afterwards, on a thread, unless tests
set APPLINK_EAGER_JOBS. Every callback is deduped. The body stored here has
already had `password` removed.
"""

import json
import logging
import threading

from django.conf import settings
from django.db import IntegrityError, connections, transaction

from billing.services import note_subscription_notification, passwords_match, settle_from_notification

from .flow import handle_ussd
from .mo import handle_mo
from .models import InboundEvent, SmsMessage

log = logging.getLogger("vendornest.callbacks")

ACK = {"statusCode": "S1000", "statusDetail": "Success"}


def accept(request, kind: str) -> dict:
    if not _ip_allowed(request):
        log.info("callback discarded for source ip")
        return ACK
    try:
        payload = json.loads(request.body.decode("utf-8") or "{}")
    except (json.JSONDecodeError, UnicodeDecodeError):
        return ACK
    return ingest(kind, payload, sync=settings.APPLINK_EAGER_JOBS)


def ingest(kind: str, payload, *, sync: bool = False) -> dict:
    """Same path the public callbacks use. sync=True runs the worker before returning."""
    if not isinstance(payload, dict):
        return ACK
    if not _application_ok(payload):
        return ACK
    if kind == "subscription" and not passwords_match(
        str(payload.get("password") or ""), settings.APPLINK_PASSWORD
    ):
        return ACK
    key = _dedupe_key(kind, payload)
    if not key:
        return ACK
    stored = _redact(payload)
    try:
        with transaction.atomic():
            event = InboundEvent.objects.create(dedupe_key=key, kind=kind, payload=stored, status="queued")
    except IntegrityError:
        return ACK
    if sync:
        process_event(event.id)
    else:
        threading.Thread(target=_run, args=(event.id,), daemon=True).start()
    return ACK


def process_event(event_id: int) -> None:
    event = InboundEvent.objects.get(pk=event_id)
    if event.status == "done":
        return
    payload = event.payload
    if event.kind == "ussd":
        handle_ussd(payload)
    elif event.kind == "sms-mo":
        _sms_mo(payload)
    elif event.kind == "sms-dlr":
        _sms_dlr(payload)
    elif event.kind == "charging":
        settle_from_notification(payload)
    elif event.kind == "subscription":
        note_subscription_notification(
            str(payload.get("subscriberId") or ""),
            str(payload.get("status") or ""),
        )
    event.status = "done"
    event.save(update_fields=["status"])


def _run(event_id: int) -> None:
    try:
        process_event(event_id)
    except Exception:
        log.exception("callback worker failed")
    finally:
        connections.close_all()


def _sms_mo(payload: dict) -> None:
    message = " ".join(str(payload.get("message") or "").split())
    source = str(payload.get("sourceAddress") or "")
    SmsMessage.objects.create(
        direction="mo",
        msisdn=source,
        body=message,
        encoding_label="",
        status_code="S1000",
        request_id=str(payload.get("requestId") or ""),
    )
    handle_mo(message, source)


def _sms_dlr(payload: dict) -> None:
    request_id = str(payload.get("requestId") or "")
    status = str(payload.get("deliveryStatus") or "").upper()
    if status == "DELIVRD":
        status = "DELIVERED"
    if not request_id:
        return
    SmsMessage.objects.filter(request_id=request_id).update(delivery_status=status)


def _application_ok(payload: dict) -> bool:
    incoming = payload.get("applicationId")
    if not incoming:
        return True
    expected = settings.APPLINK_APP_ID
    if not expected:
        return False
    return str(incoming) == expected


def _dedupe_key(kind: str, payload: dict) -> str | None:
    if kind == "ussd":
        request_id = payload.get("requestId")
        return f"ussd:{request_id}" if request_id else None
    if kind == "sms-mo":
        request_id = payload.get("requestId")
        return f"sms:{request_id}" if request_id else None
    if kind == "sms-dlr":
        request_id = payload.get("requestId")
        status = payload.get("deliveryStatus")
        return f"dlr:{request_id}:{status}" if request_id and status else None
    if kind == "charging":
        external = payload.get("externalTrxId")
        code = payload.get("statusCode")
        return f"caas:{external}:{code}" if external and code else None
    if kind == "subscription":
        subscriber = payload.get("subscriberId")
        status = payload.get("status")
        stamp = payload.get("timeStamp")
        return f"sub:{subscriber}:{status}:{stamp}" if subscriber and status and stamp else None
    return None


def _redact(payload: dict) -> dict:
    clean = dict(payload)
    if "password" in clean:
        clean["password"] = "[redacted]"
    if "otp" in clean:
        clean["otp"] = "[redacted]"
    return clean


def _ip_allowed(request) -> bool:
    raw = settings.APPLINK_CALLBACK_IPS
    if not raw:
        # ASSUMPTION: an empty allowlist means it has not been configured yet.
        # Production should set APPLINK_CALLBACK_IPS to Applink's egress range.
        return True
    allowed = {item.strip() for item in raw.split(",") if item.strip()}
    return request.META.get("REMOTE_ADDR", "") in allowed
