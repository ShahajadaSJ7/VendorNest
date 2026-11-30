"""Mobile-originated SMS for the vnest keyword.

The callback stores the inbound row, then this module decides the reply.
STOP is an unregister. vnest YES records consent and registers alerts.
Nothing here starts a CaaS charge.
"""

from django.conf import settings
from django.utils import timezone

from accounts.models import User
from accounts.phones import PhoneError, canonical_msisdn
from marketplace.models import Tender

from .client import applink_client
from .outbound import send_sms
from .sms_text import stopped_message, tender_digest, welcome_message


def handle_mo(message: str, source: str) -> str:
    tokens = message.split()
    if not tokens:
        return ""
    keyword = (settings.APPLINK_SMS_KEYWORD or "vnest").upper()
    head = tokens[0].upper()
    rest = [part.upper() for part in tokens[1:]]
    if head in {"STOP", "UNSUB", "OFF"} or (head == keyword and "STOP" in rest):
        applink_client().subscription(subscriber_id=source, action="0")
        _mirror(source, "UNREGISTERED")
        reply = stopped_message()
        send_sms(msisdn=source, message=reply)
        return reply
    if head != keyword:
        return ""
    command = rest[0] if rest else "HELP"
    if command in {"TENDERS", "LIST", "BROWSE"}:
        reply = tender_digest(_open_codes())
        send_sms(msisdn=source, message=reply)
        return reply
    if command in {"YES", "JOIN", "SUB", "SUBSCRIBE"}:
        reply = _register(source)
        send_sms(msisdn=source, message=reply)
        return reply
    reply = welcome_message(settings.APPLINK_USSD_CODE, settings.APPLINK_SMS_SHORTCODE)
    send_sms(msisdn=source, message=reply)
    return reply


def _open_codes() -> list[str]:
    now = timezone.now()
    rows = Tender.objects.filter(
        status=Tender.Status.OPEN,
        origin=Tender.Origin.PRIVATE,
        deadline__gt=now,
    ).order_by("deadline")[:3]
    return [row.code for row in rows]


def _register(source: str) -> str:
    code = settings.APPLINK_USSD_CODE
    user = _user(source)
    if user is None:
        return f"Open VendorNest on the web, then text vnest YES. Dial {code}."
    from billing.models import ConsentLog

    wording = welcome_message(code, settings.APPLINK_SMS_SHORTCODE)
    ConsentLog.objects.create(
        user=user,
        tier="alerts",
        amount="0",
        currency="BDT",
        frequency="sms-alerts",
        wording=wording,
        channel="sms",
    )
    result = applink_client().subscription(subscriber_id=source, action="1")
    if result.status_code == "S1000":
        _mirror(source, "REGISTERED")
        return f"Alerts on. Dial {code} to bid. Text STOP vnest to stop."
    if result.status_code == "E1343":
        return "This number is not on the Applink test list yet."
    return f"Alerts were not switched on ({result.status_code or 'error'}). Dial {code}."


def _mirror(source: str, status: str) -> None:
    user = _user(source)
    if user is None or not hasattr(user, "seller"):
        return
    user.seller.applink_subscription_status = status
    user.seller.save(update_fields=["applink_subscription_status", "updated_at"])


def _user(source: str):
    try:
        phone = canonical_msisdn(source)
    except PhoneError:
        return None
    return User.objects.filter(phone=phone).first()
