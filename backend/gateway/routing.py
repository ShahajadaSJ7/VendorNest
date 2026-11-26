"""Operator routing for the alert layer.

Banglalink uses the Applink adapter. Robi and Airtel would use bdapps.
Grameenphone, Teletalk and anything else would use bulk SMS. Stubs log the
route and send nothing.

Prefixes follow the public Bangladesh numbering plan. Q2: non-Banglalink
numbers cannot use Applink SMS.
"""

from accounts.phones import PhoneError, canonical_msisdn


def operator_of(raw: str) -> str:
    try:
        phone = canonical_msisdn(raw)
    except PhoneError:
        return "unknown"
    prefix = phone[3:5]
    if prefix in {"14", "19"}:
        return "banglalink"
    if prefix in {"16", "18"}:
        return "robi"
    if prefix == "15":
        return "teletalk"
    if prefix in {"13", "17"}:
        return "grameenphone"
    return "unknown"


def route_for(raw: str) -> dict:
    operator = operator_of(raw)
    if operator == "banglalink":
        return {"operator": operator, "channel": "applink", "live": True, "note": ""}
    if operator == "robi":
        return {
            "operator": operator,
            "channel": "bdapps",
            "live": False,
            "note": "would send via bdapps",
        }
    return {
        "operator": operator,
        "channel": "bulk",
        "live": False,
        "note": "would send via bulk SMS",
    }
