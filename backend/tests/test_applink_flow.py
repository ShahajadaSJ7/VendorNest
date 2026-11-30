"""Applink callback handlers, the phone simulator, and desk totals."""

import json
from datetime import timedelta

import pytest
from django.test import Client, override_settings
from django.utils import timezone
from rest_framework.authtoken.models import Token
from rest_framework.test import APIClient

from accounts.models import User
from billing.models import Charge, ConsentLog, SellerAccount
from gateway.client import ApplinkResult, applink_client
from gateway.models import InboundEvent, SmsMessage
from gateway.sms_text import analyse, welcome_message
from marketplace.models import Invitation, Tender
from marketplace.services import award, place_bid

pytestmark = pytest.mark.django_db


def _people():
    buyer = User.objects.create_user(
        "8801911000001", "demo1234", role="buyer", business_name="Nasrin School Group", district="Dhaka", can_buy=True
    )
    vendor = User.objects.create_user(
        "8801911000002", "demo1234", role="vendor", business_name="Rafiq Tailors", district="Narayanganj", can_sell=True
    )
    SellerAccount.objects.create(user=vendor)
    return buyer, vendor


def _auth(user):
    token, _ = Token.objects.get_or_create(user=user)
    client = APIClient()
    client.credentials(HTTP_AUTHORIZATION=f"Token {token.key}")
    return client


def _tender(buyer):
    return Tender.objects.create(
        code="VN-1042",
        buyer=buyer,
        title="School shirts",
        description="White shirts",
        category="tailoring",
        district="Dhaka",
        quantity="2000",
        unit="piece",
        deadline=timezone.now() + timedelta(hours=2),
        status=Tender.Status.OPEN,
    )


def test_welcome_sms_names_the_real_ussd_code_and_fits_one_part():
    body = welcome_message("*213*847#", "21213")
    profile = analyse(body)
    assert "*213*847#" in body
    assert "STOP vnest" in body
    assert "21213" in body
    assert profile["encoding"] == "gsm7"
    assert profile["parts"] == 1


def test_vnest_keyword_uses_the_sms_callback_and_dedupes():
    raw = Client()
    payload = {
        "version": "1.0",
        "applicationId": "APP_DEMO",
        "sourceAddress": "tel:8801911000002",
        "message": "vnest",
        "requestId": "mo-vnest-1",
        "encoding": "0",
    }
    first = raw.post("/api/applink/sms/receive/", data=json.dumps(payload), content_type="application/json")
    assert first.status_code == 200
    assert first.json() == {"statusCode": "S1000", "statusDetail": "Success"}
    assert "*213*847#" not in first.content.decode()
    sent = SmsMessage.objects.filter(direction="mt")
    assert sent.count() == 1
    assert "*213*847#" in sent.get().body
    raw.post("/api/applink/sms/receive/", data=json.dumps(payload), content_type="application/json")
    assert SmsMessage.objects.filter(direction="mt").count() == 1


def test_vnest_yes_stores_consent_and_does_not_charge():
    _buyer, vendor = _people()
    raw = Client()
    raw.post(
        "/api/applink/sms/receive/",
        data=json.dumps(
            {
                "version": "1.0",
                "applicationId": "APP_DEMO",
                "sourceAddress": "tel:8801911000002",
                "message": "vnest YES",
                "requestId": "mo-yes-1",
                "encoding": "0",
            }
        ),
        content_type="application/json",
    )
    assert ConsentLog.objects.filter(user=vendor, channel="sms", amount="0").count() == 1
    assert Charge.objects.count() == 0
    vendor.seller.refresh_from_db()
    assert vendor.seller.applink_subscription_status == "REGISTERED"
    reply = SmsMessage.objects.filter(direction="mt").latest("id")
    assert "Alerts on" in reply.body
    assert "*213*847#" in reply.body


def test_stop_vnest_unregisters():
    raw = Client()
    raw.post(
        "/api/applink/sms/receive/",
        data=json.dumps(
            {
                "version": "1.0",
                "applicationId": "APP_DEMO",
                "sourceAddress": "tel:8801911000002",
                "message": "STOP vnest",
                "requestId": "mo-stop-1",
                "encoding": "0",
            }
        ),
        content_type="application/json",
    )
    reply = SmsMessage.objects.filter(direction="mt").latest("id")
    assert "stopped" in reply.body.lower()


def test_simulator_ussd_and_sms_use_the_callback_handler():
    buyer, vendor = _people()
    tender = _tender(buyer)
    Invitation.objects.create(tender=tender, vendor=vendor)
    api = _auth(vendor)
    dial = api.post(
        "/api/simulator/ussd/step/",
        {"phone": "01911000002", "message": "*213*847#", "operation": "mo-init"},
        format="json",
    )
    assert dial.status_code == 200
    assert "Browse tenders" in dial.json()["screen"]
    assert InboundEvent.objects.filter(kind="ussd").count() == 1
    text = api.post("/api/simulator/sms/", {"phone": "01911000002", "message": "vnest tenders"}, format="json")
    assert text.status_code == 200
    assert "VN-1042" in text.json()["reply"]
    assert InboundEvent.objects.filter(kind="sms-mo").count() == 1


def test_place_bid_then_award_shows_spend_on_the_desk():
    buyer, vendor = _people()
    tender = _tender(buyer)
    Invitation.objects.create(tender=tender, vendor=vendor)
    bid = place_bid(vendor=vendor, code="VN-1042", amount=84500, lead_days=7, channel="web", signature="123456")
    tender.deadline = timezone.now() - timedelta(minutes=1)
    tender.status = Tender.Status.CLOSED
    tender.save(update_fields=["deadline", "status"])
    award(tender, bid.id, buyer, signature="123456")
    body = _auth(buyer).get("/api/desk/").json()
    assert body["role"] == "buyer"
    assert body["counts"]["spend_bdt"] == 84500
    assert body["counts"]["awarded"] == 1
    seller = _auth(vendor).get("/api/desk/").json()
    assert seller["role"] == "supplier"
    assert seller["counts"]["wins"] == 1
    assert seller["counts"]["won_bdt"] == 84500


@override_settings(
    APPLINK_MODE="live",
    APPLINK_APP_ID="APP_TEST",
    APPLINK_PASSWORD="test-password",
    APPLINK_SMS_SEND_URL="https://api.applink.com.bd/sms/send",
    APPLINK_CAAS_DEBIT_URL="https://api.applink.com.bd/caas/direct/debit",
    APPLINK_SUBSCRIPTION_QUERY_BASE_URL="https://api.applink.com.bd/subscription/query-base",
    APPLINK_OTP_REQUEST_URL="https://api.applink.com.bd/otp/request",
)
def test_client_branches_on_status_code_and_does_not_retry_debit(monkeypatch):
    calls = []

    def fake(self, url, payload):
        calls.append(url)
        assert payload["password"] == "test-password"
        assert "otp" not in payload or url.endswith("/otp/request")
        return ApplinkResult(body={"statusCode": "E1601", "statusDetail": "Unexpected error."})

    monkeypatch.setattr("gateway.client.ApplinkClient._http", fake)
    sms = applink_client().sms(
        {"version": "1.0", "message": "Hello", "destinationAddresses": ["tel:8801911000009"], "encoding": "0"}
    )
    assert sms.status_code == "E1601"
    assert len(calls) == 2
    debit = applink_client().caas_debit(external_trx_id="vn-1", amount="5.00", subscriber_id="tel:8801911000009")
    assert debit.status_code == "E1601"
    assert len(calls) == 3
    calls.clear()

    def ok(self, url, payload):
        calls.append(payload)
        return ApplinkResult(body={"statusCode": "S1000", "statusDetail": "Success.", "baseSize": "4"})

    monkeypatch.setattr("gateway.client.ApplinkClient._http", ok)
    base = applink_client().query_base()
    assert base.status_code == "S1000"
    assert base.body["baseSize"] == "4"
    assert set(calls[0]) == {"applicationId", "password"}
    otp = applink_client().otp_request(subscriber_id="tel:8801911000009")
    assert otp.status_code == "S1000"
    assert calls[1]["subscriberId"] == "tel:8801911000009"
    assert isinstance(calls[1]["subscriberId"], str)


def test_mock_otp_verify_rejects_the_wrong_code_without_a_new_debit():
    bad = applink_client().otp_verify(reference_no="ref-1", otp="000000")
    assert bad.status_code == "E1850"
    assert "otp" not in bad.sent_body
    good = applink_client().otp_verify(reference_no="ref-1", otp="123456")
    assert good.status_code == "S1000"
    assert Charge.objects.count() == 0
