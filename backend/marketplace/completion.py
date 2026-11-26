from django.db.models import Avg

from accounts.signing import accept_code
from common import DomainError

from .models import Rating, Tender


def confirm_completion(tender: Tender, user, signature: str) -> dict:
    accept_code(signature, purpose="completion")
    if tender.status != Tender.Status.AWARDED:
        raise DomainError("state", "Confirm completion after the work order is awarded.")
    order = getattr(tender, "work_order", None)
    if order is None:
        raise DomainError("missing", "There is no work order yet.", 404)
    if user.id == tender.buyer_id:
        order.buyer_confirmed = True
    elif user.id == order.bid.vendor_id:
        order.seller_confirmed = True
    else:
        raise DomainError("forbidden", "Only the buyer and the winning seller confirm completion.", 403)
    order.save(update_fields=["buyer_confirmed", "seller_confirmed"])
    if order.buyer_confirmed and order.seller_confirmed:
        tender.status = Tender.Status.COMPLETED
        tender.save(update_fields=["status"])
    return _state(tender, order)


def rate(tender: Tender, user, stars: int, comment: str = "") -> dict:
    if tender.status != Tender.Status.COMPLETED:
        raise DomainError("state", "Rate each other after both sides confirm completion.")
    try:
        stars = int(stars)
    except (TypeError, ValueError):
        raise DomainError("stars", "Choose 1 to 5 stars.")
    if stars < 1 or stars > 5:
        raise DomainError("stars", "Choose 1 to 5 stars.")
    order = tender.work_order
    if user.id == tender.buyer_id:
        subject = order.bid.vendor
    elif user.id == order.bid.vendor_id:
        subject = tender.buyer
    else:
        raise DomainError("forbidden", "Only the two parties rate this work.", 403)
    Rating.objects.update_or_create(
        tender=tender,
        author=user,
        defaults={"subject": subject, "stars": stars, "comment": (comment or "")[:280]},
    )
    _refresh_seller(order.bid.vendor, order)
    return _state(tender, order)


def _refresh_seller(seller, order) -> None:
    average = Rating.objects.filter(subject=seller).aggregate(avg=Avg("stars"))["avg"]
    seller.rating = average or 0
    both = Rating.objects.filter(tender=order.tender).count() >= 2
    fields = ["rating"]
    if both and not order.jobs_counted:
        seller.completed_jobs = (seller.completed_jobs or 0) + 1
        order.jobs_counted = True
        order.save(update_fields=["jobs_counted"])
        fields.append("completed_jobs")
    seller.save(update_fields=fields)


def _state(tender, order) -> dict:
    return {
        "status": tender.status,
        "buyer_confirmed": order.buyer_confirmed,
        "seller_confirmed": order.seller_confirmed,
        "ratings": [
            {"author": row.author.business_name, "stars": row.stars, "comment": row.comment}
            for row in tender.ratings.select_related("author")
        ],
    }
