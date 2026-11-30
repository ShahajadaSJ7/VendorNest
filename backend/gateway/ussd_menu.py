"""Pure USSD menu. Screens are plain ASCII. No charging happens here."""

from django.conf import settings


def home_screen() -> str:
    return (
        "VendorNest\n"
        "1 Browse tenders\n"
        "2 Place sealed bid\n"
        "3 My bids\n"
        "4 Subscription\n"
        "0 Exit"
    )


def reduce_menu(*, node: str, payload: dict, message: str, operation: str, viewer: dict) -> dict:
    payload = dict(payload or {})
    text = (message or "").strip()
    if operation == "mo-init" or node in ("", "expired"):
        return _cont("home", {}, home_screen())
    if node == "home":
        return _home(text, viewer)
    if node == "list":
        return _list(text, payload, viewer)
    if node == "code":
        return _by_code(text, payload, viewer)
    if node == "detail":
        return _detail(text, payload, viewer)
    if node == "amount":
        return _amount(text, payload)
    if node == "qty":
        return _qty(text, payload)
    if node == "days":
        return _days(text, payload)
    if node == "otp":
        return _otp(text, payload)
    if node == "confirm":
        return _confirm(text, payload)
    if node == "bids":
        return _bids(text, viewer)
    if node == "plans":
        return _plans(text)
    return _cont("home", {}, "Invalid option\n" + home_screen())


def _home(text: str, viewer: dict) -> dict:
    if text == "1":
        return _cont("list", {}, _list_screen(viewer))
    if text == "2":
        return _cont("code", {}, "Tender code:")
    if text == "3":
        return _cont("bids", {}, _bids_screen(viewer))
    if text == "4":
        return _cont("plans", {}, _plans_screen())
    if text == "0":
        return _fin("Thank you.")
    return _cont("home", {}, "Invalid option\n" + home_screen())


def _by_code(text: str, payload: dict, viewer: dict) -> dict:
    if text == "0":
        return _cont("home", {}, home_screen())
    wanted = text.strip().upper()
    for tender in viewer.get("open_tenders") or []:
        if str(tender["code"]).upper() == wanted:
            return _cont("amount", {"code": tender["code"]}, f"{tender['code']}\nAmount in BDT:")
    return _cont("code", payload, "Unknown code.\nTender code:")


def _list(text: str, payload: dict, viewer: dict) -> dict:
    if text == "0":
        return _cont("home", {}, home_screen())
    tenders = viewer.get("open_tenders") or []
    if text.isdigit() and 1 <= int(text) <= len(tenders):
        chosen = tenders[int(text) - 1]
        return _cont("detail", {"code": chosen["code"]}, _detail_screen(chosen))
    return _cont("list", payload, "Invalid option\n" + _list_screen(viewer))


def _detail(text: str, payload: dict, viewer: dict) -> dict:
    if text == "0":
        return _cont("list", {}, _list_screen(viewer))
    if text == "1" and payload.get("code"):
        return _cont("amount", payload, f"{payload['code']}\nAmount in BDT:")
    return _cont("detail", payload, "Invalid option\n1 Enter bid\n0 Back")


def _amount(text: str, payload: dict) -> dict:
    if text.isdigit() and 1 <= int(text) <= 100_000_000:
        payload = {**payload, "amount": int(text)}
        return _cont("qty", payload, "Quantity you can make:")
    return _cont("amount", payload, "Digits only, in BDT.\nAmount in BDT:")


def _qty(text: str, payload: dict) -> dict:
    if text.isdigit() and int(text) > 0:
        payload = {**payload, "quantity": int(text)}
        return _cont("days", payload, "Days to deliver:")
    return _cont("qty", payload, "Digits only.\nQuantity you can make:")


def _days(text: str, payload: dict) -> dict:
    if text.isdigit() and 1 <= int(text) <= 365:
        payload = {**payload, "days": int(text)}
        return _cont(
            "confirm",
            payload,
            f"Bid BDT {payload['amount']}\nin {payload['days']} days. Seal it?\n1 Yes\n2 No",
        )
    return _cont("days", payload, "Enter 1 to 365.\nDays to deliver:")


def _confirm(text: str, payload: dict) -> dict:
    if text == "1":
        return _cont("otp", payload, "Signing code:")
    if text == "2":
        return _cont("list", {}, "Bid cancelled.\n" + home_screen()) | {"node": "home", "payload": {}}
    return _cont("confirm", payload, "1 Yes\n2 No")


def _otp(text: str, payload: dict) -> dict:
    if text.isdigit() and len(text) >= 4:
        return {
            "node": "home",
            "payload": {},
            "screen": "Sealed until the deadline. Hidden from everyone, including the buyer.",
            "operation": "mt-fin",
            "effect": {
                "type": "place_bid",
                "code": payload.get("code"),
                "amount": payload.get("amount"),
                "days": payload.get("days"),
                "quantity": payload.get("quantity") or 1,
                "signature": text,
            },
        }
    return _cont("otp", payload, "Enter the signing code:")


def _bids(text: str, viewer: dict) -> dict:
    if text == "0":
        return _cont("home", {}, home_screen())
    return _cont("bids", {}, "Invalid option\n" + _bids_screen(viewer))


def _plans(text: str) -> dict:
    if text == "0":
        return _cont("home", {}, home_screen())
    if text == "1":
        return _plan_effect("pro", "30")
    if text == "2":
        return _plan_effect("pro_plus", "99")
    return _cont("plans", {}, "Invalid option\n" + _plans_screen())


def _plan_effect(tier: str, amount: str) -> dict:
    return {
        "node": "home",
        "payload": {},
        "screen": (
            f"No charge on USSD.\n"
            f"We SMS a link to confirm\n"
            f"BDT {amount}/mo on the web."
        ),
        "operation": "mt-fin",
        "effect": {"type": "plan_interest", "tier": tier, "amount": amount},
    }


def _list_screen(viewer: dict) -> str:
    rows = viewer.get("open_tenders") or []
    if not rows:
        return "No open invite.\n0 Back"
    lines = ["Open tenders"]
    for index, tender in enumerate(rows, start=1):
        lines.append(f"{index} {tender['code']} {tender['title']}")
    lines.append("0 Back")
    return "\n".join(lines)


def _detail_screen(tender: dict) -> str:
    return (
        f"{tender['code']} {tender['title']}\n"
        f"{tender['quantity']} {tender['unit']}, {tender['district']}\n"
        "1 Enter bid\n"
        "0 Back"
    )


def _bids_screen(viewer: dict) -> str:
    rows = viewer.get("bids") or []
    if not rows:
        return "No bids yet.\n0 Back"
    lines = ["Your bids"]
    for bid in rows[:5]:
        state = "sealed" if bid.get("sealed") else "open"
        lines.append(f"{bid['code']} {state}")
    lines.append("0 Back")
    return "\n".join(lines)


def _plans_screen() -> str:
    code = settings.APPLINK_USSD_CODE
    return (
        "Subscription\n"
        "SMS alerts for tenders.\n"
        f"Dial {code}. No charge here.\n"
        "1 Pro BDT 30/mo\n"
        "2 Pro+ BDT 99/mo\n"
        "0 Back"
    )


def _cont(node: str, payload: dict, screen: str) -> dict:
    return {"node": node, "payload": payload, "screen": screen, "operation": "mt-cont", "effect": None}


def _fin(screen: str) -> dict:
    return {"node": "home", "payload": {}, "screen": screen, "operation": "mt-fin", "effect": None}
