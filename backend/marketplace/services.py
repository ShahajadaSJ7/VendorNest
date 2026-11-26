import re
from decimal import Decimal

from django.db import transaction
from django.utils import timezone

from billing.services import quota_waived_for
from common import DomainError

from .models import Bid, Invitation, Tender, WorkOrder

ASCII_TITLE = re.compile(r"^[\x20-\x7E]+$")


def place_bid(*, vendor, code: str, amount, lead_days, channel: str, note: str = "", quantity=1, signature: str = "", joint: bool = False, partners=None) -> Bid:
    if not (vendor.can_sell or vendor.role == "vendor"):
        raise DomainError("role", "Turn on selling for this business before you bid.", 403)
    from accounts.signing import accept_code

    accept_code(signature, purpose="bid")
    try:
        amount = int(amount)
        lead_days = int(lead_days)
    except (TypeError, ValueError):
        raise DomainError("bad_amount", "Enter a whole taka amount and a number of days.")
    if amount < 1 or amount > 100_000_000:
        raise DomainError("bad_amount", "Enter a whole taka amount.")
    if lead_days < 1 or lead_days > 365:
        raise DomainError("bad_days", "Lead time must be between 1 and 365 days.")
    with transaction.atomic():
        try:
            tender = Tender.objects.select_for_update().get(code=code)
        except Tender.DoesNotExist:
            raise DomainError("missing", "No tender with that code.", 404)
        now = timezone.now()
        if tender.origin == Tender.Origin.PUBLIC:
            raise DomainError("public", "Public notices cannot be bid on here.")
        if tender.status != Tender.Status.OPEN or tender.deadline <= now:
            raise DomainError("closed", "This tender is not accepting bids.")
        invited = Invitation.objects.filter(tender=tender, vendor=vendor).exists()
        existing = Bid.objects.filter(tender=tender, vendor=vendor).first()
        version = (existing.version + 1) if existing else 1
        bid, _ = Bid.objects.update_or_create(
            tender=tender,
            vendor=vendor,
            defaults={
                "amount_bdt": amount,
                "lead_days": lead_days,
                "quantity": int(quantity or 1),
                "note": (note or "")[:280],
                "channel": channel,
                "waiver_applied": quota_waived_for(vendor, tender.buyer),
                "quota_waived": quota_waived_for(vendor, tender.buyer),
                "version": version,
                "signature_ref": f"sign-bid-v{version}",
                "invited": invited,
                "joint": bool(joint),
            },
        )
        if joint and partners:
            from .models import JointPartner

            bid.partners.all().delete()
            for phone in partners:
                JointPartner.objects.create(bid=bid, phone=str(phone))
        return bid


def open_tender(tender: Tender, *, now=None) -> Tender:
    now = now or timezone.now()
    with transaction.atomic():
        tender = Tender.objects.select_for_update().get(pk=tender.pk)
        if tender.status == Tender.Status.AWARDED:
            return tender
        if tender.status == Tender.Status.CLOSED:
            return tender
        if tender.deadline > now:
            raise DomainError("early", "Sealed bids stay closed until the deadline.")
        if tender.status != Tender.Status.OPEN:
            raise DomainError("state", "This tender cannot be opened.")
        tender.status = Tender.Status.CLOSED
        tender.opened_at = now
        tender.opening_snapshot = [
            {
                "bid_id": bid.id,
                "seller": bid.vendor.business_name,
                "amount_bdt": bid.amount_bdt,
                "lead_days": bid.lead_days,
                "quantity": bid.quantity,
                "version": bid.version,
                "signature_ref": bid.signature_ref,
            }
            for bid in tender.bids.select_related("vendor")
        ]
        tender.save(update_fields=["status", "opened_at", "opening_snapshot"])
        return tender


def open_due(now=None) -> list[str]:
    now = now or timezone.now()
    opened = []
    due = Tender.objects.filter(status=Tender.Status.OPEN, deadline__lte=now)
    for tender in due:
        open_tender(tender, now=now)
        opened.append(tender.code)
        _notify_opened(tender)
    return opened


def award(tender: Tender, bid_id: int, buyer, signature: str = "") -> WorkOrder:
    if tender.buyer_id != buyer.id:
        raise DomainError("forbidden", "Only the buyer can award this tender.", 403)
    from accounts.signing import accept_code

    accept_code(signature, purpose="award")
    if tender.status != Tender.Status.CLOSED:
        raise DomainError("sealed", "Bids stay sealed until the deadline. Award after they close.")
    with transaction.atomic():
        tender = Tender.objects.select_for_update().get(pk=tender.pk)
        if hasattr(tender, "work_order"):
            return tender.work_order
        try:
            bid = tender.bids.select_related("vendor").get(pk=bid_id)
        except Bid.DoesNotExist:
            raise DomainError("missing", "That bid is not on this tender.", 404)
        tender.status = Tender.Status.AWARDED
        tender.save(update_fields=["status"])
        return WorkOrder.objects.create(
            tender=tender,
            bid=bid,
            reference=f"WO-{tender.code}",
        )


def validate_new_tender(data: dict) -> dict:
    title = (data.get("title") or "").strip()
    if not title or not ASCII_TITLE.match(title):
        raise DomainError(
            "title",
            "The short title must be plain Latin letters so it fits on a USSD screen. Put Bangla in the Bangla title.",
        )
    if len(title) > 80:
        raise DomainError("title", "Keep the title under 80 characters.")
    try:
        quantity = Decimal(str(data.get("quantity")))
    except Exception:
        raise DomainError("quantity", "Enter a quantity.")
    if quantity <= 0:
        raise DomainError("quantity", "Quantity must be greater than zero.")
    unit = (data.get("unit") or "").strip()
    district = (data.get("district") or "").strip()
    category = (data.get("category") or "").strip()
    if not unit or not district or not category:
        raise DomainError("fields", "Category, district and unit are required.")
    deadline = data.get("deadline")
    if deadline is None:
        raise DomainError("deadline", "Set a bid deadline.")
    if timezone.is_naive(deadline):
        deadline = timezone.make_aware(deadline, timezone.get_current_timezone())
    if deadline <= timezone.now():
        raise DomainError("deadline", "The deadline must be in the future.")
    return {
        "title": title,
        "title_bn": (data.get("title_bn") or "").strip()[:120],
        "description": (data.get("description") or "").strip()[:2000],
        "category": category[:32],
        "district": district[:64],
        "quantity": quantity,
        "unit": unit[:24],
        "deadline": deadline,
    }


def next_code() -> str:
    latest = Tender.objects.order_by("-id").values_list("code", flat=True).first()
    number = 1000
    if latest and latest.startswith("VN-"):
        try:
            number = int(latest.split("-")[1]) + 1
        except ValueError:
            number = 1000 + Tender.objects.count() + 1
    return f"VN-{number}"


def commercial_visible(tender: Tender) -> bool:
    return tender.status in (Tender.Status.CLOSED, Tender.Status.AWARDED, Tender.Status.COMPLETED)


def _notify_opened(tender: Tender) -> None:
    from gateway.outbound import send_sms
    from gateway.sms_text import opened_message

    phones = {tender.buyer.phone}
    phones.update(tender.bids.values_list("vendor__phone", flat=True))
    body = opened_message(tender.code)
    for phone in phones:
        send_sms(msisdn=phone, message=body, tender_code=tender.code)
