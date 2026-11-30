"""Desk figures computed from the database. No cached counters."""

from datetime import timedelta
from decimal import Decimal, InvalidOperation

from django.db.models import Count, Sum
from django.db.models.functions import TruncMonth
from django.utils import timezone

from accounts.models import User
from billing.models import Charge, SellerAccount
from gateway.models import SmsMessage

from .models import Bid, Tender, WorkOrder


def desk_for(user) -> dict:
    if user.is_staff or user.role == User.Role.STAFF:
        payload = admin_desk()
    elif user.can_buy and not user.can_sell:
        payload = buyer_desk(user)
    elif user.can_sell and not user.can_buy:
        payload = supplier_desk(user)
    elif user.can_buy and user.can_sell:
        payload = buyer_desk(user)
        payload["supplier"] = supplier_desk(user)
        payload["role"] = "both"
    else:
        payload = admin_desk()
    payload["business_name"] = user.business_name
    return payload


def buyer_desk(user) -> dict:
    tenders = Tender.objects.filter(buyer=user, origin=Tender.Origin.PRIVATE)
    status_rows = {row["status"]: row["n"] for row in tenders.values("status").annotate(n=Count("id"))}
    open_ids = tenders.filter(status=Tender.Status.OPEN).values("id")
    sealed = Bid.objects.filter(tender_id__in=open_ids).count()
    spend = (
        WorkOrder.objects.filter(tender__buyer=user).aggregate(total=Sum("bid__amount_bdt"))["total"] or 0
    )
    recent = [
        {
            "code": row.code,
            "title": row.title,
            "status": row.status,
            "bids": row.bid_count,
        }
        for row in tenders.annotate(bid_count=Count("bids")).order_by("-created_at")[:6]
    ]
    return {
        "role": "buyer",
        "counts": {
            "tenders": tenders.count(),
            "open": status_rows.get(Tender.Status.OPEN, 0),
            "closed": status_rows.get(Tender.Status.CLOSED, 0),
            "awarded": status_rows.get(Tender.Status.AWARDED, 0) + status_rows.get(Tender.Status.COMPLETED, 0),
            "sealed_bids": sealed,
            "spend_bdt": int(spend),
        },
        "status": status_rows,
        "months": _months(Bid.objects.filter(tender__buyer=user)),
        "channels": _channels(Bid.objects.filter(tender__buyer=user)),
        "recent": recent,
    }


def supplier_desk(user) -> dict:
    bids = Bid.objects.filter(vendor=user)
    wins = WorkOrder.objects.filter(bid__vendor=user)
    won = wins.aggregate(total=Sum("bid__amount_bdt"))["total"] or 0
    invited = user.invitations.count()
    bid_count = bids.count()
    win_count = wins.count()
    return {
        "role": "supplier",
        "counts": {
            "bids": bid_count,
            "wins": win_count,
            "invited": invited,
            "win_rate": round(100 * win_count / bid_count) if bid_count else 0,
            "won_bdt": int(won),
            "open_bids": bids.filter(tender__status=Tender.Status.OPEN).count(),
        },
        "months": _months(bids),
        "channels": _channels(bids),
        "recent": [
            {
                "code": bid.tender.code,
                "title": bid.tender.title,
                "status": bid.tender.status,
                "channel": bid.channel,
                "amount_bdt": None if bid.tender.status == Tender.Status.OPEN else bid.amount_bdt,
                "sealed": bid.tender.status == Tender.Status.OPEN,
            }
            for bid in bids.select_related("tender").order_by("-updated_at")[:6]
        ],
    }


def admin_desk() -> dict:
    tenders = Tender.objects.filter(origin=Tender.Origin.PRIVATE)
    status_rows = {row["status"]: row["n"] for row in tenders.values("status").annotate(n=Count("id"))}
    spend = WorkOrder.objects.aggregate(total=Sum("bid__amount_bdt"))["total"] or 0
    return {
        "role": "admin",
        "counts": {
            "businesses": User.objects.exclude(role=User.Role.STAFF).count(),
            "buyers": User.objects.filter(can_buy=True).count(),
            "suppliers": User.objects.filter(can_sell=True).count(),
            "tenders": tenders.count(),
            "bids": Bid.objects.count(),
            "sealed_bids": Bid.objects.filter(tender__status=Tender.Status.OPEN).count(),
            "spend_bdt": int(spend),
            "sms": SmsMessage.objects.filter(direction="mt").count(),
            "plans": SellerAccount.objects.exclude(tier=SellerAccount.Tier.FREE).count(),
            "settled_fees": str(_settled_fees()),
        },
        "status": status_rows,
        "months": _months(Bid.objects.all()),
        "channels": _channels(Bid.objects.all()),
        "recent": [
            {
                "code": row.code,
                "title": row.title,
                "status": row.status,
                "bids": row.bid_count,
                "buyer": row.buyer.business_name,
            }
            for row in tenders.select_related("buyer").annotate(bid_count=Count("bids")).order_by("-created_at")[:8]
        ],
    }


def _settled_fees() -> Decimal:
    total = Decimal("0")
    for amount in Charge.objects.filter(status=Charge.Status.SETTLED).values_list("amount", flat=True):
        try:
            total += Decimal(str(amount))
        except (InvalidOperation, TypeError):
            continue
    return total


def _months(qs) -> list[dict]:
    start = timezone.now() - timedelta(days=170)
    rows = (
        qs.filter(created_at__gte=start)
        .annotate(month=TruncMonth("created_at"))
        .values("month")
        .annotate(n=Count("id"))
        .order_by("month")
    )
    series = []
    for row in rows:
        stamp = row["month"]
        if stamp is None:
            continue
        series.append({"label": stamp.strftime("%b"), "bids": row["n"]})
    return series


def _channels(qs) -> list[dict]:
    rows = qs.values("channel").annotate(n=Count("id")).order_by("channel")
    return [{"label": row["channel"] or "web", "bids": row["n"]} for row in rows]
