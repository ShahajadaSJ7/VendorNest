#!/usr/bin/env python3
"""Safe Applink checks for the owner's machine or the VPS.

Reads credentials from the environment or from backend/.env.
Calls subscriber base size, then one SMS to the test number.
Does not call CaaS, so it cannot charge a mobile account.
Prints statusCode and statusDetail only. The API key is never printed.
"""

from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PRODUCTION = "https://api.applink.com.bd"


def load_env(path: Path) -> None:
    if not path.is_file():
        return
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def post(url: str, body: dict) -> dict:
    data = json.dumps(body).encode("utf-8")
    request = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/json;charset=utf-8"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            raw = response.read().decode("utf-8", "replace")
            http = response.status
    except urllib.error.HTTPError as exc:
        raw = exc.read().decode("utf-8", "replace")
        http = exc.code
    except Exception as exc:
        return {"http": 0, "error": type(exc).__name__}
    try:
        parsed = json.loads(raw) if raw else {}
    except json.JSONDecodeError:
        return {"http": http, "error": "bad_json"}
    if not isinstance(parsed, dict):
        return {"http": http, "error": "unexpected_body"}
    summary = {
        "http": http,
        "statusCode": parsed.get("statusCode"),
        "statusDetail": parsed.get("statusDetail"),
    }
    if "baseSize" in parsed:
        summary["baseSize"] = parsed.get("baseSize")
    if parsed.get("requestId"):
        summary["requestId"] = parsed.get("requestId")
    destinations = []
    for item in parsed.get("destinationResponses") or []:
        if isinstance(item, dict):
            destinations.append(
                {"statusCode": item.get("statusCode"), "statusDetail": item.get("statusDetail")}
            )
    if destinations:
        summary["destinations"] = destinations
    return summary


def egress_ip() -> str:
    try:
        with urllib.request.urlopen("https://api.ipify.org", timeout=10) as response:
            return response.read().decode("utf-8", "replace").strip()
    except Exception as exc:
        return f"unknown ({type(exc).__name__})"


def main() -> int:
    load_env(ROOT / "backend" / ".env")
    load_env(ROOT / ".env")
    app_id = os.environ.get("APPLINK_APP_ID", "")
    password = os.environ.get("APPLINK_PASSWORD", "")
    if not app_id or not password or password == "replace-me" or "XXXX" in app_id:
        print("Set APPLINK_APP_ID and APPLINK_PASSWORD in backend/.env first.", file=sys.stderr)
        return 2
    base_url = os.environ.get(
        "APPLINK_SUBSCRIPTION_QUERY_BASE_URL", f"{PRODUCTION}/subscription/query-base"
    )
    sms_url = os.environ.get("APPLINK_SMS_SEND_URL", f"{PRODUCTION}/sms/send")
    number = os.environ.get("APPLINK_SMOKE_MSISDN", "8801911000009")
    if not number.startswith("tel:"):
        number = "tel:" + number
    sms_body = {
        "applicationId": app_id,
        "password": password,
        "version": "1.0",
        "message": "VendrNest check. No charge.",
        "destinationAddresses": [number],
        "encoding": "0",
        "deliveryStatusRequest": "0",
    }
    source = os.environ.get("APPLINK_SMS_SOURCE", "21213")
    if source:
        sms_body["sourceAddress"] = source
    report = {
        "egress_ip": egress_ip(),
        "provisioned_host_expected": "37.111.200.207",
        "base_size": post(base_url, {"applicationId": app_id, "password": password}),
        "sms_send": post(sms_url, sms_body),
    }
    print(json.dumps(report, indent=2))
    codes = [report["base_size"].get("statusCode"), report["sms_send"].get("statusCode")]
    if "E1303" in codes:
        print(
            "E1303 means this computer's public IP is not allowed. "
            "Add the egress IP above in the Applink portal, or run this on the host 37.111.200.207.",
            file=sys.stderr,
        )
    if "E1343" in codes or any(
        item.get("statusCode") == "E1343"
        for item in report["sms_send"].get("destinations") or []
    ):
        print(
            "E1343 means the test number is not whitelisted. "
            "Add it in the Applink portal while the app is in Limited Production.",
            file=sys.stderr,
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
