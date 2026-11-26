"""USSD session store and effects.

The session row lives in the database with a two-minute TTL so more than one
process can continue it. Redis is a later swap, not this MVP.
"""

from datetime import timedelta

from django.conf import settings
from django.utils import timezone

from accounts.models import User
from accounts.phones import PhoneError, canonical_msisdn
from marketplace.models import Bid, Tender
from marketplace.services import commercial_visible, place_bid
from common import DomainError

from .outbound import send_sms, send_ussd
from .sms_text import plan_message
from .ussd_menu import reduce_menu
from .models import UssdSession


def handle_ussd(payload: dict, *, now=None) -> None:
    now = now or timezone.now()
    operation = payload.get("ussdOperation")
    session_id = str(payload.get("sessionId") or "")
    source = str(payload.get("sourceAddress") or "")
    message = str(payload.get("message") or "")
    if not session_id or operation not in ("mo-init", "mo-cont"):
        return
    if operation == "mo-init":
        UssdSession.objects.filter(session_id=session_id).delete()
        session = UssdSession.objects.create(
            session_id=session_id,
            source_address=source,
            node="home",
            payload={},
            expires_at=now + timedelta(seconds=settings.USSD_SESSION_TTL_SECONDS),
        )
        node, stored = "home", {}
    else:
        session = UssdSession.objects.filter(session_id=session_id).first()
        if session is None or session.expires_at <= now:
            if session is not None:
                session.delete()
            send_ussd(
                session_id=session_id,
                destination=source,
                message="Session expired. Dial again.",
                operation="mt-fin",
            )
            return
        node, stored = session.node, session.payload or {}

    user = _user_for(source)
    if user is None or user.role != User.Role.VENDOR:
        send_ussd(
            session_id=session_id,
            destination=source,
            message="This number is not a VendorNest vendor. Register on the web.",
            operation="mt-fin",
        )
        UssdSession.objects.filter(session_id=session_id).delete()
        return

    viewer = _viewer(user, now)
    result = reduce_menu(
        node=node,
        payload=stored,
        message=message,
        operation=operation,
        viewer=viewer,
    )
    effect = result.get("effect")
    screen = result["screen"]
    mt = result["operation"]
    if effect and effect.get("type") == "place_bid":
        try:
            place_bid(
                vendor=user,
                code=effect["code"],
                amount=effect["amount"],
                lead_days=effect["days"],
                quantity=effect.get("quantity") or 1,
                signature=effect.get("signature") or "",
                channel=Bid.Channel.USSD,
            )
        except DomainError as exc:
            screen = _bid_error(exc.code)
            mt = "mt-cont"
            result["node"] = "home"
            result["payload"] = {}
    elif effect and effect.get("type") == "plan_interest":
        # Interest only. The OTP charge happens later on the web, never here.
        send_sms(
            msisdn=user.phone,
            message=plan_message(effect["tier"].title(), effect["amount"]),
        )
    send_ussd(session_id=session_id, destination=source, message=screen, operation=mt)
    if mt == "mt-fin":
        UssdSession.objects.filter(session_id=session_id).delete()
        return
    session.node = result["node"]
    session.payload = result["payload"]
    session.expires_at = now + timedelta(seconds=settings.USSD_SESSION_TTL_SECONDS)
    session.save(update_fields=["node", "payload", "expires_at", "updated_at"])


def _user_for(source: str):
    try:
        phone = canonical_msisdn(source)
    except PhoneError:
        return None
    return User.objects.filter(phone=phone).first()


def _viewer(user, now) -> dict:
    invites = (
        Tender.objects.filter(
            invitations__vendor=user,
            status=Tender.Status.OPEN,
            deadline__gt=now,
        )
        .distinct()
        .order_by("deadline")
    )
    open_tenders = [
        {
            "code": tender.code,
            "title": _ascii(tender.title),
            "quantity": _qty(tender.quantity),
            "unit": _ascii(tender.unit),
            "district": _ascii(tender.district),
        }
        for tender in invites
    ]
    bids = []
    for bid in Bid.objects.filter(vendor=user).select_related("tender"):
        bids.append(
            {
                "code": bid.tender.code,
                "sealed": not commercial_visible(bid.tender),
            }
        )
    return {"open_tenders": open_tenders, "bids": bids}


def _bid_error(code: str) -> str:
    from .ussd_menu import home_screen

    if code == "cap":
        lead = "Free plan: 1 open bid.\nSubscribe on the web.\nNo charge on USSD."
    elif code == "not_invited":
        lead = "Not invited."
    elif code == "closed":
        lead = "Tender is closed."
    else:
        lead = "Bid was not saved."
    return lead + "\n" + home_screen()


def _ascii(text: str) -> str:
    cleaned = "".join(ch if 32 <= ord(ch) < 127 else " " for ch in text or "")
    return " ".join(cleaned.split())[:28] or "Item"


def _qty(value) -> str:
    text = format(value, "f").rstrip("0").rstrip(".")
    return text or "0"
