"""Best-overall score.

Q9 assumption: placeholder weights, price first, then delivery, rating,
verification and completed jobs. New sellers are not punished for having no
stars; the reason says "new seller".
"""

LEVEL_SCORE = {"basic": 0.4, "verified": 0.75, "verified_plus": 1.0}


def rank_bids(bids, mode: str) -> list[dict]:
    rows = []
    prices = [bid.amount_bdt for bid in bids] or [1]
    days = [bid.lead_days for bid in bids] or [1]
    low_p, high_p = min(prices), max(prices)
    low_d, high_d = min(days), max(days)
    for bid in bids:
        price_score = 1 if high_p == low_p else 1 - (bid.amount_bdt - low_p) / (high_p - low_p)
        day_score = 1 if high_d == low_d else 1 - (bid.lead_days - low_d) / (high_d - low_d)
        level = getattr(bid.vendor, "verification", "basic")
        rating = float(bid.vendor.rating or 0)
        jobs = bid.vendor.completed_jobs or 0
        rating_score = (rating / 5) if rating else 0.5
        job_score = min(jobs, 5) / 5
        weighted = (
            0.50 * price_score
            + 0.20 * day_score
            + 0.15 * rating_score
            + 0.10 * LEVEL_SCORE.get(level, 0.4)
            + 0.05 * job_score
        )
        if rating:
            trust = f"{rating:.1f} stars"
        else:
            trust = "new seller"
        reason = f"Best overall: price weighed most, {bid.lead_days}-day delivery, {trust}."
        rows.append({"bid": bid, "score": round(weighted, 3), "reason": reason})
    if mode == "best":
        rows.sort(key=lambda row: (-row["score"], row["bid"].amount_bdt, row["bid"].id))
    else:
        rows.sort(key=lambda row: (row["bid"].amount_bdt, row["bid"].lead_days, row["bid"].id))
    return rows
