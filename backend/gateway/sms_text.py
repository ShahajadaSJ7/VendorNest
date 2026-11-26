"""SMS length rules.

Bangla is UCS-2: 70 characters in one part, 67 in each part once the message
is concatenated (the user-data header takes the rest). GSM-7 is 160 / 153.

Applink's SMS encoding enum is 0 (text), 240 (flash) and 245 (binary). There
is no published UCS-2 code, so Bangla messages omit `encoding` rather than
inventing one. UNVERIFIED against a live send: the platform is documented to
split Bangla at 70 characters per part.
"""

GSM7 = set(
    "@£$¥èéùìòÇ\nØø\rÅåΔ_ΦΓΛΩΠΨΣΘΞÆæßÉ !\"#¤%&'()*+,-./0123456789:;<=>?"
    "¡ABCDEFGHIJKLMNOPQRSTUVWXYZÄÖÑÜ§¿abcdefghijklmnopqrstuvwxyzäöñüà"
)


def analyse(text: str) -> dict:
    text = text or ""
    if text and all(ch in GSM7 for ch in text):
        encoding = "gsm7"
        single, multi = 160, 153
    else:
        encoding = "ucs2"
        single, multi = 70, 67
    n = len(text)
    if n <= single:
        parts, per = 1, single
    else:
        per = multi
        parts = (n + per - 1) // per
    return {"encoding": encoding, "characters": n, "parts": parts, "per_part": per}


def invite_message(code: str, ussd_code: str) -> str:
    body = f"VendorNest: {code} বিড করুন {ussd_code} কোড দিয়ে।"
    profile = analyse(body)
    if profile["encoding"] != "ucs2" or profile["parts"] != 1:
        body = f"VendorNest {code} বিড {ussd_code}"
    return body


def opened_message(code: str) -> str:
    body = f"VendorNest: {code} বিড খোলা হয়েছে।"
    if analyse(body)["parts"] != 1:
        body = f"VendorNest: {code} bids are open."
    return body


def plan_message(label: str, amount: str) -> str:
    return f"VendorNest: {label} BDT {amount}/mo. Confirm on the web. No charge yet."
