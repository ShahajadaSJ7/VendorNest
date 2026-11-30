"""Applink HTTP client.

Payloads follow the Applink curl reference: every value is a string, optional
fields are omitted, and HTTP 200 is not success. Branch on statusCode.
CaaS direct debit returns P1003 (OTP sent, not paid). Never retry that call.

Credentials come from Django settings, which read the environment. They are
not logged.
"""

import json
import logging
import urllib.error
import urllib.request
import uuid
from dataclasses import dataclass, field

from django.conf import settings

from accounts.phones import PhoneError, canonical_msisdn

log = logging.getLogger("vendornest.applink")

TRANSIENT = {"E1318", "E1319", "E1341", "E1601", "E1602", "E1603"}

# The statusCode that means this call did what it is supposed to do.
# Anything else is a failure even when the HTTP status is 200.
EXPECTED = {
    "sms-send": "S1000",
    "ussd-send": "S1000",
    "subscription-send": "S1000",
    "subscription-query-base": "S1000",
    "subscription-charging-info": "S1000",
    "otp-request": "S1000",
    "otp-verify": "S1000",
    "caas-otp-generation": "P1003",
    "caas-otp-verify": "S1000",
}


@dataclass
class ApplinkResult:
    body: dict
    local_error: str | None = None
    sent_body: dict = field(default_factory=dict)

    @property
    def status_code(self) -> str | None:
        return (self.body or {}).get("statusCode")

    @property
    def status_detail(self) -> str:
        return str((self.body or {}).get("statusDetail") or "")


class ApplinkClient:
    def sms(self, body: dict) -> ApplinkResult:
        blocked = self._blocked_destinations(body.get("destinationAddresses") or [])
        if blocked and settings.APPLINK_MODE == "limited":
            return self._whitelist_sms(body, blocked)
        return self._call(
            service="sms-send",
            url=settings.APPLINK_SMS_SEND_URL,
            body=body,
            retry=True,
        )

    def ussd(self, body: dict) -> ApplinkResult:
        if self._number_blocked(body.get("destinationAddress")):
            return ApplinkResult(
                body={
                    "statusCode": "E1343",
                    "statusDetail": "The MSISDN is not whitelisted.",
                    "version": "1.0",
                },
                sent_body=body,
            )
        return self._call(
            service="ussd-send",
            url=settings.APPLINK_USSD_SEND_URL,
            body=body,
            retry=True,
        )

    def caas_debit(self, *, external_trx_id: str, amount: str, subscriber_id: str) -> ApplinkResult:
        body = {
            "externalTrxId": external_trx_id,
            "amount": amount,
            "paymentInstrumentName": "Mobile Account",
            "subscriberId": subscriber_id,
            "Currency": "BDT",
        }
        if self._number_blocked(subscriber_id):
            return ApplinkResult(
                body={"statusCode": "E1343", "statusDetail": "The MSISDN is not whitelisted.", "externalTrxId": external_trx_id},
                sent_body=body,
            )
        # Never retry generation. A second call can start a second charge.
        return self._call(
            service="caas-otp-generation",
            url=settings.APPLINK_CAAS_DEBIT_URL,
            body=body,
            retry=False,
        )

    def caas_verify(self, *, reference_no: str, otp: str, source_address: str) -> ApplinkResult:
        body = {"referenceNo": reference_no, "otp": otp, "sourceAddress": source_address}
        if settings.APPLINK_MODE == "mock":
            if otp != settings.DEMO_OTP:
                return ApplinkResult(
                    body={"statusCode": "E1850", "statusDetail": "Invalid OTP."},
                    sent_body={"referenceNo": reference_no, "sourceAddress": source_address},
                )
            return ApplinkResult(
                body={"statusCode": "S1000", "statusDetail": "Success."},
                sent_body={"referenceNo": reference_no, "sourceAddress": source_address},
            )
        return self._call(
            service="caas-otp-verify",
            url=settings.APPLINK_CAAS_OTP_VERIFY_URL,
            body=body,
            retry=False,
        )

    def subscription(self, *, subscriber_id: str, action: str) -> ApplinkResult:
        body = {"subscriberId": subscriber_id, "action": str(action)}
        if self._number_blocked(subscriber_id):
            return ApplinkResult(
                body={"statusCode": "E1343", "statusDetail": "The MSISDN is not whitelisted."},
                sent_body=body,
            )
        return self._call(
            service="subscription-send",
            url=settings.APPLINK_SUBSCRIPTION_SEND_URL,
            body=body,
            retry=False,
        )

    def query_base(self) -> ApplinkResult:
        """Subscriber count. No MSISDN and no charge. The safe connectivity check."""
        return self._call(
            service="subscription-query-base",
            url=settings.APPLINK_SUBSCRIPTION_QUERY_BASE_URL,
            body={},
            retry=True,
        )

    def subscription_status(self, subscriber_ids: list[str]) -> ApplinkResult:
        """Status lookup. subscriberIds is an array, at most ten tel: values."""
        ids = [str(item) for item in subscriber_ids[:10]]
        blocked = self._blocked_destinations(ids)
        body = {"subscriberIds": ids}
        if blocked and settings.APPLINK_MODE == "limited" and len(blocked) == len(ids):
            return ApplinkResult(
                body={"statusCode": "E1343", "statusDetail": "The MSISDN is not whitelisted."},
                sent_body=body,
            )
        return self._call(
            service="subscription-charging-info",
            url=settings.APPLINK_SUBSCRIPTION_CHARGING_INFO_URL,
            body=body,
            retry=True,
        )

    def otp_request(self, *, subscriber_id: str) -> ApplinkResult:
        """Subscription activation OTP. referenceNo stays on the server."""
        body = {"subscriberId": subscriber_id}
        if self._number_blocked(subscriber_id):
            return ApplinkResult(
                body={"statusCode": "E1343", "statusDetail": "The MSISDN is not whitelisted."},
                sent_body=body,
            )
        return self._call(
            service="otp-request",
            url=settings.APPLINK_OTP_REQUEST_URL,
            body=body,
            retry=False,
        )

    def otp_verify(self, *, reference_no: str, otp: str) -> ApplinkResult:
        """Verify a subscription OTP. A wrong code is E1850 — do not request a new one yet."""
        body = {"referenceNo": str(reference_no), "otp": str(otp)}
        if settings.APPLINK_MODE == "mock":
            if str(otp) != str(settings.DEMO_OTP):
                return ApplinkResult(
                    body={"statusCode": "E1850", "statusDetail": "Invalid OTP."},
                    sent_body={"referenceNo": str(reference_no)},
                )
            return ApplinkResult(
                body={
                    "version": "1.0",
                    "statusCode": "S1000",
                    "statusDetail": "Success",
                    "subscriptionStatus": "REGISTERED",
                    "subscriberId": "",
                },
                sent_body={"referenceNo": str(reference_no)},
            )
        return self._call(
            service="otp-verify",
            url=settings.APPLINK_OTP_VERIFY_URL,
            body=body,
            retry=False,
        )

    def _call(self, *, service: str, url: str, body: dict, retry: bool) -> ApplinkResult:
        body = _as_strings(body)
        if settings.APPLINK_MODE == "mock":
            return ApplinkResult(body=self._mock(service, body), sent_body=_public_body(body))
        if not url:
            log.warning("applink %s is not configured", service)
            return ApplinkResult(body={}, local_error="endpoint_not_configured", sent_body=_public_body(body))
        if not settings.APPLINK_APP_ID or not settings.APPLINK_PASSWORD:
            return ApplinkResult(body={}, local_error="missing_credentials", sent_body=_public_body(body))
        payload = _as_strings(
            {"applicationId": settings.APPLINK_APP_ID, "password": settings.APPLINK_PASSWORD, **body}
        )
        result = self._http(url, payload)
        if retry and result.status_code in TRANSIENT:
            result = self._http(url, payload)
        result.sent_body = _public_body(body)
        if result.status_code and result.status_code != EXPECTED.get(service):
            log.info("applink %s unexpected status %s", service, result.status_code)
        return result

    def _http(self, url: str, payload: dict) -> ApplinkResult:
        data = json.dumps(payload).encode("utf-8")
        request = urllib.request.Request(
            url,
            data=data,
            headers={"Content-Type": "application/json;charset=utf-8"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=15) as response:
                raw = response.read().decode("utf-8")
        except urllib.error.HTTPError as exc:
            raw = exc.read().decode("utf-8", errors="replace")
        except Exception as exc:
            log.warning("applink transport error %s", type(exc).__name__)
            return ApplinkResult(body={}, local_error="transport")
        try:
            parsed = json.loads(raw) if raw else {}
        except json.JSONDecodeError:
            return ApplinkResult(body={}, local_error="bad_json")
        code = parsed.get("statusCode")
        log.info("applink status %s", code)
        return ApplinkResult(body=parsed if isinstance(parsed, dict) else {})

    def _mock(self, service: str, body: dict) -> dict:
        if service == "sms-send":
            rid = "mock" + uuid.uuid4().hex[:12]
            dests = []
            for addr in body.get("destinationAddresses") or []:
                dests.append(
                    {
                        "timeStamp": "20190103165801",
                        "address": addr,
                        "messageId": rid,
                        "statusCode": "S1000",
                        "statusDetail": "Success",
                    }
                )
            return {
                "version": "1.0",
                "requestId": rid,
                "destinationResponses": dests,
                "statusCode": "S1000",
                "statusDetail": "Success.",
            }
        if service == "ussd-send":
            return {
                "version": "1.0",
                "requestId": "mock-ussd",
                "timeStamp": "20190103165801",
                "statusCode": "S1000",
                "statusDetail": "Success.",
            }
        if service == "caas-otp-generation":
            ext = body["externalTrxId"]
            return {
                "timeStamp": "2023-11-08T08:02:16.913Z",
                "externalTrxId": ext,
                "statusDetail": "Request successfully proceed. OTP will send to user.",
                "requestCorrelator": "mock-ref-" + ext,
                "internalTrxId": "mock-int-" + ext,
                "statusCode": "P1003",
            }
        if service == "subscription-send":
            registered = body.get("action") == "1"
            return {
                "version": "1.0",
                "statusCode": "S1000",
                "statusDetail": "Success.",
                "subscriptionStatus": "REGISTERED" if registered else "UNREGISTERED",
            }
        if service == "subscription-query-base":
            return {
                "baseSize": "0",
                "version": "1.0",
                "statusCode": "S1000",
                "statusDetail": "Success.",
            }
        if service == "subscription-charging-info":
            rows = []
            for subscriber in body.get("subscriberIds") or []:
                rows.append(
                    {
                        "subscriberId": subscriber,
                        "subscriptionStatus": "UNREGISTERED",
                        "statusCode": "S1000",
                        "statusDetail": "Request was successfully processed",
                    }
                )
            return {
                "version": "1.0",
                "destinationResponses": rows,
                "statusCode": "S1000",
                "statusDetail": "Success.",
            }
        if service == "otp-request":
            return {
                "version": "1.0",
                "statusCode": "S1000",
                "statusDetail": "Success",
                "referenceNo": "mock-otp-" + uuid.uuid4().hex[:12],
            }
        if service == "otp-verify":
            return {
                "version": "1.0",
                "statusCode": "S1000",
                "statusDetail": "Success",
                "subscriptionStatus": "REGISTERED",
                "subscriberId": "",
            }
        return {"statusCode": "E1312", "statusDetail": "The request is invalid."}

    def _number_blocked(self, address: str | None) -> bool:
        if settings.APPLINK_MODE != "limited":
            return False
        try:
            phone = canonical_msisdn(address or "")
        except PhoneError:
            return True
        allowed = set()
        for item in settings.APPLINK_WHITELIST:
            try:
                allowed.add(canonical_msisdn(item))
            except PhoneError:
                continue
        return phone not in allowed

    def _blocked_destinations(self, addresses: list) -> list[str]:
        if settings.APPLINK_MODE != "limited":
            return []
        return [addr for addr in addresses if self._number_blocked(addr)]

    def _whitelist_sms(self, body: dict, blocked: list[str]) -> ApplinkResult:
        dests = []
        for addr in body.get("destinationAddresses") or []:
            code = "E1343" if addr in blocked else "S1000"
            dests.append(
                {
                    "address": addr,
                    "statusCode": code,
                    "statusDetail": "The MSISDN is not whitelisted." if code == "E1343" else "Success",
                    "messageId": "",
                    "timeStamp": "",
                }
            )
        top = "S1000" if all(item["statusCode"] == "S1000" for item in dests) else "E1343"
        return ApplinkResult(
            body={"version": "1.0", "requestId": "", "destinationResponses": dests, "statusCode": top, "statusDetail": "The MSISDN is not whitelisted."},
            sent_body=body,
        )


def applink_client() -> ApplinkClient:
    return ApplinkClient()


def _as_strings(body: dict) -> dict:
    """Applink rejects numbers, nulls and empty strings. Drop empties, keep lists."""
    clean = {}
    for key, value in body.items():
        if value is None or value == "":
            continue
        if isinstance(value, list):
            items = [str(item) for item in value if item not in (None, "")]
            if items:
                clean[key] = items
            continue
        if isinstance(value, dict):
            nested = {str(k): str(v) for k, v in value.items() if v not in (None, "")}
            if nested:
                clean[key] = nested
            continue
        if isinstance(value, bool):
            continue
        clean[key] = str(value)
    return clean


def _public_body(body: dict) -> dict:
    hidden = {"otp", "password"}
    return {key: value for key, value in body.items() if key not in hidden}
