"""One-off Applink charges for Verified+, featured boost and verified-reach.

P1003 does not unlock anything. The charging notification does.
Prices are pilot prices.
"""

import uuid

from django.conf import settings

from accounts.phones import to_tel
from accounts.review import VerificationCase, mark_paid
from common import DomainError

from .models import Charge, ConsentLog
from .plans import FEATURED_BOOST_AMOUNT, PILOT_LABEL, VERIFIED_PLUS_AMOUNT, VERIFIED_REACH_LABEL
from .services import ensure_seller

REACH_CHARGE = "1500.00"


def start_verified_plus(user, license_no: str, accept: bool, wording: str) -> dict:
    if not (user.can_sell or user.role == "vendor"):
        raise DomainError("role", "Only a seller can request Verified+.", 403)
    expected = verified_plus_wording()
    if not accept or wording.strip() != expected:
        raise DomainError("consent", "Record the Verified+ consent before the charge.")
    if len(license_no.strip()) < 4:
        raise DomainError("license", "Enter the trade licence number.")
    case = VerificationCase.objects.create(
        user=user,
        level=VerificationCase.Level.VERIFIED_PLUS,
        trade_license_no=license_no.strip()[:64],
        payment_settled=False,
    )
    payload = _begin_charge(
        user,
        purpose=Charge.Purpose.VERIFIED_PLUS,
        amount=VERIFIED_PLUS_AMOUNT,
        wording=expected,
        frequency="once",
    )
    case.charge_id = payload["charge_id"]
    case.save(update_fields=["charge"])
    payload["case_id"] = case.id
    payload["pilot_label"] = PILOT_LABEL
    return payload


def start_featured(user, tender, accept: bool, wording: str) -> dict:
    _buyer_guard(user, tender)
    expected = featured_wording()
    if not accept or wording.strip() != expected:
        raise DomainError("consent", "Record the featured-boost consent before the charge.")
    from marketplace.models import Boost

    if tender.boosts.filter(kind=Boost.Kind.FEATURED, status=Boost.Status.PAID).exists():
        raise DomainError("boost", "This tender is already featured.")
    payload = _begin_charge(
        user,
        purpose=Charge.Purpose.FEATURED,
        amount=FEATURED_BOOST_AMOUNT,
        wording=expected,
        frequency="once",
    )
    Boost.objects.create(
        tender=tender,
        kind=Boost.Kind.FEATURED,
        amount=FEATURED_BOOST_AMOUNT,
        price_label=f"৳{FEATURED_BOOST_AMOUNT} one-off. {PILOT_LABEL}.",
        status=Boost.Status.PENDING,
        charge_id=payload["charge_id"],
    )
    payload["pilot_label"] = PILOT_LABEL
    return payload


def start_verified_reach(user, tender, accept: bool, wording: str) -> dict:
    _buyer_guard(user, tender)
    from marketplace.models import Boost

    used = Boost.objects.filter(
        tender__buyer=user,
        kind=Boost.Kind.VERIFIED_REACH,
        status__in=[Boost.Status.FREE, Boost.Status.PAID],
    ).count()
    if user.is_anchor and used < 3:
        Boost.objects.create(
            tender=tender,
            kind=Boost.Kind.VERIFIED_REACH,
            amount="0.00",
            price_label=f"{VERIFIED_REACH_LABEL} after 3 free tenders. This one is free for an anchor buyer.",
            status=Boost.Status.FREE,
        )
        from marketplace.boosts import alert_verified_reach

        alert_verified_reach(tender)
        return {
            "status": "free",
            "settled": True,
            "free_anchor": True,
            "remaining_free": 2 - used,
            "pilot_label": PILOT_LABEL,
            "price_label": VERIFIED_REACH_LABEL,
            "message": "Free for this anchor buyer. No charge was sent.",
        }
    expected = reach_wording()
    if not accept or wording.strip() != expected:
        raise DomainError("consent", "Record the verified-reach consent before the charge.")
    payload = _begin_charge(
        user,
        purpose=Charge.Purpose.VERIFIED_REACH,
        amount=REACH_CHARGE,
        wording=expected,
        frequency="once",
    )
    Boost.objects.create(
        tender=tender,
        kind=Boost.Kind.VERIFIED_REACH,
        amount=REACH_CHARGE,
        price_label=f"{VERIFIED_REACH_LABEL}. {PILOT_LABEL}.",
        status=Boost.Status.PENDING,
        charge_id=payload["charge_id"],
    )
    payload["pilot_label"] = PILOT_LABEL
    payload["price_label"] = VERIFIED_REACH_LABEL
    return payload


def fulfill(charge: Charge) -> None:
    if charge.purpose == Charge.Purpose.VERIFIED_PLUS:
        mark_paid(charge)
        return
    if charge.purpose in (Charge.Purpose.FEATURED, Charge.Purpose.VERIFIED_REACH):
        from marketplace.boosts import mark_boost_paid

        mark_boost_paid(charge)


def verified_plus_wording() -> str:
    return (
        f"I agree to a one-off Verified+ check of BDT {VERIFIED_PLUS_AMOUNT} "
        f"on my Banglalink mobile account. Currency: BDT. Frequency: once. {PILOT_LABEL}."
    )


def featured_wording() -> str:
    return (
        f"I agree to a one-off featured boost of BDT {FEATURED_BOOST_AMOUNT} "
        f"on my Banglalink mobile account. Currency: BDT. Frequency: once. {PILOT_LABEL}."
    )


def reach_wording() -> str:
    return (
        f"I agree to a one-off verified-reach alert of BDT {REACH_CHARGE} "
        f"on my Banglalink mobile account. The published pilot band is {VERIFIED_REACH_LABEL}. "
        f"Currency: BDT. Frequency: once. {PILOT_LABEL}."
    )


def _buyer_guard(user, tender) -> None:
    if tender.buyer_id != user.id:
        raise DomainError("forbidden", "Only the buyer can add reach to this tender.", 403)
    if tender.origin == "public":
        raise DomainError("public", "Public notices are not boosted.")
    if tender.status != "open":
        raise DomainError("closed", "Reach can be added while the tender is open.")


def _begin_charge(user, purpose: str, amount: str, wording: str, frequency: str) -> dict:
    ensure_seller(user)
    consent = ConsentLog.objects.create(
        user=user,
        tier=purpose,
        amount=amount,
        currency="BDT",
        frequency=frequency,
        wording=wording,
        channel="web",
    )
    external = "vn" + uuid.uuid4().hex[:20]
    charge = Charge.objects.create(
        user=user,
        external_trx_id=external,
        purpose=purpose,
        amount=amount,
        currency="BDT",
        status=Charge.Status.PENDING,
        consent=consent,
    )
    from gateway.client import applink_client

    result = applink_client().caas_debit(
        external_trx_id=charge.external_trx_id,
        amount=charge.amount,
        subscriber_id=to_tel(user.phone),
    )
    body = result.body or {}
    if body.get("statusCode") != "P1003":
        charge.status = Charge.Status.FAILED
        charge.save(update_fields=["status"])
        raise DomainError("charge", body.get("statusDetail") or "The charge did not start.")
    charge.status = Charge.Status.OTP_PENDING
    charge.request_correlator = str(body.get("requestCorrelator") or "")
    charge.save(update_fields=["status", "request_correlator"])
    payload = {
        "status": "otp_pending",
        "status_code": "P1003",
        "settled": False,
        "charge_id": charge.id,
        "amount": amount,
        "message": "OTP sent. Nothing has been charged yet.",
    }
    if settings.APPLINK_MODE == "mock":
        payload["mock_otp"] = settings.DEMO_OTP
    return payload
