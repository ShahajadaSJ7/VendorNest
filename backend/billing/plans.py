"""Seller plans from the master context, section 10.10.

Every figure is a pilot price, to be validated. Bidding is free.
Quotas count matched-tender alerts per week, not bids.

Q10 assumption: Pro allows 10 alerts a week and Pro+ allows 30.
The document leaves the paid quotas undecided and only fixes Free at 2.
"""

PILOT_LABEL = "Pilot price, to be validated"

TIERS = {
    "free": {
        "label": "Free",
        "amount": "0.00",
        "price_label": "৳0",
        "currency": "BDT",
        "frequency": None,
        "weekly_alerts": 2,
        "early_minutes": 0,
        "neighbouring": False,
        "priority": False,
    },
    "pro": {
        "label": "Pro",
        "amount": "30.00",
        "price_label": "৳30",
        "currency": "BDT",
        "frequency": "monthly",
        "weekly_alerts": 10,
        "early_minutes": 30,
        "neighbouring": False,
        "priority": False,
    },
    "pro_plus": {
        "label": "Pro+",
        "amount": "99.00",
        "price_label": "৳99",
        "currency": "BDT",
        "frequency": "monthly",
        "weekly_alerts": 30,
        "early_minutes": 30,
        "neighbouring": True,
        "priority": True,
    },
}

# Q13: Verified+ sits inside the documented ৳49–৳199 band. Pilot, not settled.
VERIFIED_PLUS_AMOUNT = "99.00"
# Q12: featured boost amount is undecided. A small one-off, labelled pilot.
FEATURED_BOOST_AMOUNT = "20.00"
VERIFIED_REACH_LABEL = "৳1,500–৳3,000"


def consent_wording(tier_id: str) -> str:
    tier = TIERS[tier_id]
    return (
        f"I agree to a {tier['frequency']} {tier['label']} seller plan of "
        f"BDT {tier['amount']} on my Banglalink mobile account. "
        f"Currency: BDT. Frequency: {tier['frequency']}. "
        f"{PILOT_LABEL}. I can stop the plan from this page or by texting STOP."
    )


def public_tiers():
    rows = []
    for key, tier in TIERS.items():
        rows.append(
            {
                "id": key,
                "label": tier["label"],
                "amount": tier["amount"],
                "price_label": tier["price_label"],
                "currency": tier["currency"],
                "frequency": tier["frequency"],
                "weekly_alerts": tier["weekly_alerts"],
                "early_minutes": tier["early_minutes"],
                "neighbouring": tier["neighbouring"],
                "priority": tier["priority"],
                "pilot": True,
                "pilot_label": PILOT_LABEL,
                "wording": consent_wording(key) if tier["frequency"] else None,
            }
        )
    return rows
