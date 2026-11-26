"""Featured boost and verified-reach after a charge settles.

Q12 assumption: Dhaka neighbours Gazipur and Narayanganj, and each of those
neighbours Dhaka. Other districts have no neighbour in this pilot.
"""

from gateway.outbound import send_sms

NEIGHBOURS = {
    "Dhaka": ["Gazipur", "Narayanganj"],
    "Gazipur": ["Dhaka"],
    "Narayanganj": ["Dhaka"],
}


def mark_boost_paid(charge) -> None:
    from .models import Boost, Tender

    boost = Boost.objects.select_related("tender").filter(charge=charge).first()
    if not boost or boost.status == Boost.Status.PAID:
        return
    boost.status = Boost.Status.PAID
    boost.save(update_fields=["status"])
    tender = boost.tender
    if boost.kind == Boost.Kind.FEATURED:
        tender.boosted = True
        tender.save(update_fields=["boosted"])
        _alert(tender, _neighbour_sellers(tender), "Featured")
    else:
        _alert(tender, _verified_sellers(tender), "Verified reach")


def alert_verified_reach(tender) -> None:
    _alert(tender, _verified_sellers(tender), "Verified reach")


def _neighbour_sellers(tender):
    from django.contrib.auth import get_user_model

    User = get_user_model()
    districts = NEIGHBOURS.get(tender.district, [])
    return User.objects.filter(can_sell=True, category=tender.category, district__in=districts)


def _verified_sellers(tender):
    from django.contrib.auth import get_user_model

    User = get_user_model()
    return User.objects.filter(
        can_sell=True,
        category=tender.category,
        verification__in=["verified", "verified_plus"],
    )


def _alert(tender, sellers, label: str) -> None:
    for seller in sellers:
        send_sms(
            msisdn=seller.phone,
            message=f"VendorNest {label}: {tender.code}. Dial *141#.",
            tender_code=tender.code,
        )
