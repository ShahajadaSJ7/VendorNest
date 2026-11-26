"""Applink HTTP client.

Payloads follow the Applink-as-a-Skill catalog (sms-send, ussd-send,
caas-otp-generation, caas-otp-verify, subscription-register/unregister).
HTTP 200 is not success. Branch on statusCode. P1003 is pending, not paid.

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


@dataclass
class ApplinkResult:
    body: dict
    local_error: str | None = None
    sent_body: dict = field(default_factory=dict)

    @property
    def status_code(self) -> str | None:
        return (self.body or {}).get("statusCode")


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
        body = {"subscriberId": subscriber_id, "action": action}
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

    def _call(self, *, service: str, url: str, body: dict, retry: bool) -> ApplinkResult:
        if settings.APPLINK_MODE == "mock":
            return ApplinkResult(body=self._mock(service, body), sent_body=body)
        if not url:
            log.warning("applink %s is not configured", service)
            return ApplinkResult(body={}, local_error="endpoint_not_configured", sent_body=body)
        if not settings.APPLINK_APP_ID or not settings.APPLINK_PASSWORD:
            return ApplinkResult(body={}, local_error="missing_credentials", sent_body=body)
        payload = {"applicationId": settings.APPLINK_APP_ID, "password": settings.APPLINK_PASSWORD, **body}
        result = self._http(url, payload)
        if retry and result.status_code in TRANSIENT:
            result = self._http(url, payload)
        result.sent_body = body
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
        return ApplinkResult(body=parsed)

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
