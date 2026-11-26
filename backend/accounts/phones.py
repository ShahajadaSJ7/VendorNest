"""MSISDN helpers.

ASSUMPTION: demo numbers are unmasked Banglalink MSISDNs. When Applink masking
is on, subscriberId is opaque and will not match a phone row.
"""


class PhoneError(ValueError):
    pass


def canonical_msisdn(raw: str) -> str:
    digits = "".join(ch for ch in str(raw or "") if ch.isdigit())
    if digits.startswith("880") and len(digits) == 13:
        return digits
    if digits.startswith("0") and len(digits) == 11:
        return "880" + digits[1:]
    if len(digits) == 10 and digits.startswith("1"):
        return "880" + digits
    raise PhoneError("Enter a Bangladeshi mobile number.")


def to_tel(raw: str) -> str:
    text = str(raw or "").strip()
    if text.startswith("tel:"):
        rest = text[4:].strip()
        if rest.startswith("+"):
            rest = rest[1:]
        # Keep an already-opaque tel value if it is not a normal MSISDN.
        try:
            return "tel:" + canonical_msisdn(rest)
        except PhoneError:
            return "tel:" + rest
    return "tel:" + canonical_msisdn(text)


def display_phone(canonical: str) -> str:
    if canonical.startswith("880") and len(canonical) == 13:
        return "0" + canonical[3:]
    return canonical
