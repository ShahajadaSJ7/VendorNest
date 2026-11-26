from accounts.phones import display_phone
from billing.services import ensure_seller, seller_payload


def user_payload(user) -> dict:
    seller = ensure_seller(user) if user.role == "vendor" else None
    plan = seller_payload(user) if seller else {"tier": None, "status": None}
    return {
        "id": user.id,
        "phone": display_phone(user.phone),
        "role": user.role,
        "can_buy": user.can_buy or user.role == "buyer",
        "can_sell": user.can_sell or user.role == "vendor",
        "verification": getattr(user, "verification", "basic"),
        "badge_text": getattr(user, "badge_text", "") or "Phone confirmed by OTP",
        "referral_code": user.referral_code or "",
        "category": user.category,
        "business_name": user.business_name,
        "business_name_bn": user.business_name_bn,
        "district": user.district,
        "badge_phone": user.badge_phone,
        "badge_trade": user.badge_trade,
        "is_staff": user.is_staff,
        "tier": plan.get("tier"),
        "tier_status": plan.get("status"),
    }
