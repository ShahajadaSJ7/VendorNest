from django.conf import settings

from .client import applink_client
from .models import SmsMessage, UssdScreen
from .sms_text import analyse


def send_sms(*, msisdn: str, message: str, tender_code: str = "", scheduled_for=None) -> SmsMessage:
    profile = analyse(message)
    from .routing import route_for

    route = route_for(msisdn)
    if not route["live"]:
        return SmsMessage.objects.create(
            direction="mt",
            msisdn=msisdn,
            body=message,
            encoding_label=profile["encoding"],
            characters=profile["characters"],
            parts=profile["parts"],
            status_code="STUB",
            status_detail=route["note"][:160],
            tender_code=tender_code,
            channel=route["channel"],
            live=False,
            route_note=route["note"],
            scheduled_for=scheduled_for,
        )
    from accounts.phones import to_tel

    body = {
        "version": "1.0",
        "message": message,
        "destinationAddresses": [to_tel(msisdn)],
        "deliveryStatusRequest": "1",
    }
    if settings.APPLINK_SMS_SOURCE:
        body["sourceAddress"] = settings.APPLINK_SMS_SOURCE
    # GSM-7 can declare encoding 0. Bangla omits it: no UCS-2 enum is published.
    if profile["encoding"] == "gsm7":
        body["encoding"] = "0"
    result = applink_client().sms(body)
    response = result.body or {}
    per = (response.get("destinationResponses") or [{}])[0]
    return SmsMessage.objects.create(
        direction="mt",
        msisdn=msisdn,
        body=message,
        encoding_label=profile["encoding"],
        characters=profile["characters"],
        parts=profile["parts"],
        applink_encoding=body.get("encoding", ""),
        status_code=per.get("statusCode") or response.get("statusCode") or (result.local_error or ""),
        status_detail=(per.get("statusDetail") or response.get("statusDetail") or "")[:160],
        request_id=str(response.get("requestId") or ""),
        tender_code=tender_code,
        channel="applink",
        live=True,
        route_note="",
        scheduled_for=scheduled_for,
    )


def send_ussd(*, session_id: str, destination: str, message: str, operation: str) -> UssdScreen:
    message = guard_ussd(message)
    body = {
        "version": "1.0",
        "message": message,
        "sessionId": session_id,
        "ussdOperation": operation,
        "destinationAddress": destination,
        "encoding": "440",
    }
    result = applink_client().ussd(body)
    code = (result.body or {}).get("statusCode") or (result.local_error or "")
    return UssdScreen.objects.create(
        session_id=session_id,
        operation=operation,
        message=message,
        status_code=code,
    )


def guard_ussd(message: str) -> str:
    """USSD encoding 440 is plain ASCII. Drop anything else before it is sent."""
    cleaned = []
    for ch in message.replace("\t", " "):
        if ch == "\n" or 32 <= ord(ch) < 127:
            cleaned.append(ch)
        else:
            cleaned.append(" ")
    text = "".join(cleaned)
    while "  " in text:
        text = text.replace("  ", " ")
    text = "\n".join(line.strip() for line in text.split("\n"))
    if len(text) > 160:
        text = text[:157] + "..."
    return text
