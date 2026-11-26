from django.utils import timezone

from .models import Tender
from .services import commercial_visible


def bid_payload(bid, *, reveal: bool) -> dict:
    data = {
        "id": bid.id,
        "vendor_id": bid.vendor_id,
        "business_name": bid.vendor.business_name,
        "business_name_bn": bid.vendor.business_name_bn,
        "badge_phone": bid.vendor.badge_phone,
        "badge_trade": bid.vendor.badge_trade,
        "badge_text": bid.vendor.badge_text,
        "channel": bid.channel,
        "waiver_applied": bid.waiver_applied,
        "sealed": not reveal,
        "submitted_at": bid.updated_at.isoformat(),
    }
    if reveal:
        data["amount_bdt"] = bid.amount_bdt
        data["lead_days"] = bid.lead_days
        data["note"] = bid.note
    return data


def tender_payload(tender: Tender, viewer) -> dict:
    reveal = commercial_visible(tender)
    is_buyer = viewer.id == tender.buyer_id
    bids = []
    # AC-06: no bid rows before the deadline. Count only. Q21: after close, a seller sees their own bid.
    if reveal:
        for bid in tender.bids.select_related("vendor"):
            if is_buyer or viewer.is_staff or bid.vendor_id == viewer.id:
                bids.append(bid_payload(bid, reveal=is_buyer or viewer.is_staff or bid.vendor_id == viewer.id))
    return {
        "id": tender.id,
        "code": tender.code,
        "title": tender.title,
        "title_bn": tender.title_bn,
        "description": tender.description,
        "category": tender.category,
        "district": tender.district,
        "quantity": format(tender.quantity, "f").rstrip("0").rstrip("."),
        "unit": tender.unit,
        "deadline": tender.deadline.isoformat(),
        "status": tender.status,
        "opened_at": tender.opened_at.isoformat() if tender.opened_at else None,
        "bid_count": tender.bids.count(),
        "buyer_id": tender.buyer_id,
        "buyer": tender.buyer.business_name,
        "server_now": timezone.now().isoformat(),
        "sealed": not reveal,
        "origin": tender.origin,
        "source_name": tender.source_name,
        "source_url": tender.source_url,
        "biddable": tender.origin != "public" and tender.status == "open",
        "boosted": tender.boosted,
        "buyer_is_anchor": tender.buyer.is_anchor,
        "bids": bids,
        "invited": [
            {
                "id": item.vendor_id,
                "business_name": item.vendor.business_name,
                "badge_trade": item.vendor.badge_trade,
            }
            for item in tender.invitations.select_related("vendor")
        ],
        "work_order_id": getattr(getattr(tender, "work_order", None), "id", None) if reveal else None,
    }
