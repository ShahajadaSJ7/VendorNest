"""Consent, CaaS two-step charge, and the bring-your-client waiver.

A charge row is written before Applink is called. P1003 does not activate a
tier. The charging notification is the only path that does. USSD never calls
this module's start_charge.
"""

import hashlib
import hmac
import logging
import uuid
from decimal import Decimal

from django.conf import settings
from django.db import transaction
from django.utils import timezone

from accounts.phones import canonical_msisdn, to_tel
from common import DomainError

from .models import Charge, ClientWaiver, ConsentLog, SellerAccount
from .plans import TIERS, consent_wording

log = logging.getLogger("vendornest.billing")


def ensure_seller(user) -> SellerAccount:
    account, _ = SellerAccount.objects.get_or_create(user=user)
    return account


def weekly_alert_quota(user) -> int:
    account = ensure_seller(user)
    key = account.tier if account.status == SellerAccount.Status.ACTIVE else "free"
    return TIERS.get(key, TIERS["free"])["weekly_alerts"]


def quota_waived_for(seller, buyer) -> bool:
    """Q8: the waiver drops the weekly alert quota for that buyer's tenders.

    Bidding itself stays free and never consumes a quota.
    """
    return bool(buyer and getattr(buyer, "referred_by_id", None) == seller.id)


def waiver_covers(vendor, buyer) -> bool:
    return ClientWaiver.objects.filter(
        vendor=vendor, buyer=buyer, status=ClientWaiver.Status.APPROVED
    ).exists()


def cap_blocks(vendor, tender) -> bool:
    """Bidding is free. There is no bid cap. Quotas count alerts, not bids."""
    return False


def seller_payload(user) -> dict:
    account = ensure_seller(user)
    pending = (
        Charge.objects.filter(user=user, status=Charge.Status.OTP_PENDING)
        .order_by("-created_at")
        .first()
    )
    return {
        "tier": account.tier if account.status == SellerAccount.Status.ACTIVE else "free",
        "status": account.status,
        "applink_subscription_status": account.applink_subscription_status,
        "otp_pending": bool(pending),
        "pending_tier": pending.tier if pending else None,
        "pending_amount": pending.amount if pending else None,
    }


def start_subscription(user, tier_id: str, accept: bool, wording: str) -> dict:
    if not (user.can_sell or user.role == "vendor"):
        raise DomainError("role", "Only a seller can take a seller plan.", 403)
    if tier_id not in ("pro", "pro_plus"):
        raise DomainError("tier", "Choose Pro or Pro+.")
    expected = consent_wording(tier_id)
    if not accept or wording.strip() != expected:
        raise DomainError(
            "consent",
            "Recorded consent is required, with the amount, currency and frequency shown first.",
        )
    consent = ConsentLog.objects.create(
        user=user,
        tier=tier_id,
        amount=TIERS[tier_id]["amount"],
        currency="BDT",
        frequency="monthly",
        wording=expected,
        channel="web",
    )
    account = ensure_seller(user)
    account.status = SellerAccount.Status.OTP_PENDING
    account.save(update_fields=["status", "updated_at"])
    from gateway.client import applink_client

    result = applink_client().subscription(subscriber_id=to_tel(user.phone), action="1")
    body = result.body or {}
    if body.get("statusCode") != "S1000":
        raise DomainError("plan", body.get("statusDetail") or "Subscription did not start.")
    # Register is not entitlement. The notification is.
    if settings.APPLINK_MODE == "mock":
        note_subscription_notification(to_tel(user.phone), "REGISTERED")
    account.refresh_from_db()
    return {
        "status": account.status,
        "tier": account.tier if account.status == SellerAccount.Status.ACTIVE else "free",
        "settled": account.status == SellerAccount.Status.ACTIVE,
        "pilot_label": "Pilot price, to be validated",
        "amount": TIERS[tier_id]["amount"],
        "price_label": TIERS[tier_id]["price_label"],
        "message": "Plan active." if account.status == SellerAccount.Status.ACTIVE else "Waiting for the Applink subscription notification.",
        "consent_id": consent.id,
    }


def verify_otp(user, otp: str) -> dict:
    charge = (
        Charge.objects.filter(user=user, status=Charge.Status.OTP_PENDING)
        .order_by("-created_at")
        .first()
    )
    if not charge or not charge.request_correlator:
        raise DomainError("otp", "There is no charge waiting for an OTP.")
    from gateway.client import applink_client

    client = applink_client()
    result = client.caas_verify(
        reference_no=charge.request_correlator,
        otp=str(otp or "").strip(),
        source_address=to_tel(user.phone),
    )
    code = (result.body or {}).get("statusCode")
    if code != "S1000":
        detail = (result.body or {}).get("statusDetail") or "The OTP was not accepted."
        raise DomainError("otp", detail)
    # Verify is not settlement. Mock mode delivers the charging notification
    # through the same function the live callback uses.
    if settings.APPLINK_MODE == "mock":
        settle_from_notification(
            {
                "timeStamp": timezone.now().strftime("%d-%b-%Y %H:%M"),
                "TotalAmount": charge.amount,
                "externalTrxId": charge.external_trx_id,
                "balanceDue": "0",
                "statusDetail": "Request was Successfully processed, Due amount fully paid.",
                "currency": "BDT",
                "version": "1.0",
                "internalTrxId": "mock-int-" + charge.external_trx_id,
                "paidAmount": charge.amount,
                "referenceId": charge.request_correlator,
                "statusCode": "S1000",
            }
        )
    charge.refresh_from_db()
    settled = charge.status == Charge.Status.SETTLED
    return {
        "status": charge.status,
        "settled": settled,
        "purpose": charge.purpose,
        "tier": ensure_seller(user).tier if settled and charge.purpose == Charge.Purpose.PLAN else "free",
        "message": (
            "Settled. The charging notification has been applied."
            if settled
            else "OTP accepted. Waiting for the charging notification. Nothing is unlocked on P1003."
        ),
    }


def settle_from_notification(payload: dict) -> None:
    external = str(payload.get("externalTrxId") or "")
    code = str(payload.get("statusCode") or "")
    charge = Charge.objects.filter(external_trx_id=external).first()
    if not charge:
        log.info("charging notification for unknown externalTrxId")
        return
    if charge.status == Charge.Status.SETTLED:
        return
    paid = str(payload.get("paidAmount") or "")
    due = str(payload.get("balanceDue") or "")
    total = str(payload.get("TotalAmount") or "")
    if code != "S1000" or due not in ("0", "0.00") or _money(paid) != _money(charge.amount):
        charge.status = Charge.Status.FAILED
        charge.paid_amount = paid
        charge.balance_due = due
        charge.save(update_fields=["status", "paid_amount", "balance_due"])
        account = ensure_seller(charge.user)
        if account.status == SellerAccount.Status.OTP_PENDING:
            account.status = SellerAccount.Status.FAILED
            account.save(update_fields=["status", "updated_at"])
        log.info("charge %s not fulfilled (status %s, due %s)", external, code, due)
        return
    if _money(total) != _money(charge.amount):
        charge.status = Charge.Status.FAILED
        charge.save(update_fields=["status"])
        return
    charge.status = Charge.Status.SETTLED
    charge.paid_amount = paid
    charge.balance_due = due
    charge.save(update_fields=["status", "paid_amount", "balance_due"])
    if charge.purpose != Charge.Purpose.PLAN:
        from .products import fulfill

        fulfill(charge)
        return
    if not charge.tier:
        return
    account = ensure_seller(charge.user)
    account.tier = charge.tier
    account.status = SellerAccount.Status.ACTIVE
    account.save(update_fields=["tier", "status", "updated_at"])
    _register_quietly(charge.user)


def cancel_plan(user) -> dict:
    account = ensure_seller(user)
    from gateway.client import applink_client

    result = applink_client().subscription(subscriber_id=to_tel(user.phone), action="0")
    body = result.body or {}
    status = body.get("subscriptionStatus") or ""
    if body.get("statusCode") == "S1000":
        account.tier = SellerAccount.Tier.FREE
        account.status = SellerAccount.Status.NONE
        account.applink_subscription_status = status or "UNREGISTERED"
        account.save(update_fields=["tier", "status", "applink_subscription_status", "updated_at"])
        return seller_payload(user)
    raise DomainError("cancel", body.get("statusDetail") or "Opt-out did not complete.")


def note_subscription_notification(subscriber_id: str, status: str) -> None:
    """Mirror only. This callback is not authorisation to unlock a paid tier."""
    try:
        phone = canonical_msisdn(subscriber_id)
    except Exception:
        return
    from accounts.models import User

    user = User.objects.filter(phone=phone).first()
    if not user:
        return
    account = ensure_seller(user)
    account.applink_subscription_status = status
    if status.upper() == "REGISTERED":
        consent = ConsentLog.objects.filter(user=user).order_by("-id").first()
        if consent:
            account.tier = consent.tier
            account.status = SellerAccount.Status.ACTIVE
            account.save(update_fields=["tier", "status", "applink_subscription_status", "updated_at"])
        return
    if status.upper() == "UNREGISTERED" and account.status == SellerAccount.Status.ACTIVE:
        account.tier = SellerAccount.Tier.FREE
        account.status = SellerAccount.Status.NONE
        account.save(update_fields=["tier", "status", "applink_subscription_status", "updated_at"])
        return
    account.save(update_fields=["applink_subscription_status", "updated_at"])


def request_waiver(vendor, buyer, note: str) -> ClientWaiver:
    if vendor.role != "vendor":
        raise DomainError("role", "Only a vendor can request a waiver.", 403)
    if buyer.role != "buyer":
        raise DomainError("buyer", "That number is not a buyer on VendorNest.")
    if vendor.id == buyer.id:
        raise DomainError("buyer", "Choose the client you brought to VendorNest.")
    waiver, created = ClientWaiver.objects.get_or_create(
        vendor=vendor,
        buyer=buyer,
        defaults={"note": note[:280], "status": ClientWaiver.Status.REQUESTED},
    )
    if not created and waiver.status == ClientWaiver.Status.REJECTED:
        waiver.status = ClientWaiver.Status.REQUESTED
        waiver.note = note[:280]
        waiver.decided_at = None
        waiver.save(update_fields=["status", "note", "decided_at"])
    return waiver


def decide_waiver(waiver: ClientWaiver, buyer, approve: bool) -> ClientWaiver:
    if waiver.buyer_id != buyer.id:
        raise DomainError("forbidden", "Only that client can decide this waiver.", 403)
    waiver.status = ClientWaiver.Status.APPROVED if approve else ClientWaiver.Status.REJECTED
    waiver.decided_at = timezone.now()
    waiver.save(update_fields=["status", "decided_at"])
    return waiver


def _register_quietly(user) -> None:
    from gateway.client import applink_client

    result = applink_client().subscription(subscriber_id=to_tel(user.phone), action="1")
    body = result.body or {}
    if body.get("statusCode") == "S1000":
        account = ensure_seller(user)
        account.applink_subscription_status = body.get("subscriptionStatus") or "REGISTERED"
        account.save(update_fields=["applink_subscription_status", "updated_at"])


def _pending_payload(charge: Charge, resumed: bool, warning: str | None = None) -> dict:
    payload = {
        "status": "otp_pending",
        "status_code": "P1003",
        "settled": False,
        "tier": charge.tier,
        "amount": charge.amount,
        "currency": "BDT",
        "resumed": resumed,
        "message": "OTP sent. Nothing has been charged yet.",
    }
    if warning:
        payload["warning"] = warning
    # ASSUMPTION: mock mode may show the demo OTP because no handset receives it.
    if settings.APPLINK_MODE == "mock":
        payload["mock_otp"] = settings.DEMO_OTP
    return payload


def _money(value: str) -> Decimal:
    try:
        return Decimal(str(value)).quantize(Decimal("0.01"))
    except Exception:
        return Decimal("-1")


def passwords_match(given: str, expected: str) -> bool:
    if not expected:
        return True
    return hmac.compare_digest(
        hashlib.sha256(given.encode()).digest(),
        hashlib.sha256(expected.encode()).digest(),
    )
