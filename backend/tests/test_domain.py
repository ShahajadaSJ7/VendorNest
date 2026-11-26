import json
from datetime import timedelta

import pytest
from django.contrib.auth import get_user_model
from django.test import Client, override_settings
from django.utils import timezone
from rest_framework.authtoken.models import Token
from rest_framework.test import APIClient

from billing.models import Charge, SellerAccount
from billing.plans import consent_wording
from gateway.models import SmsMessage, UssdScreen, UssdSession
from gateway.outbound import guard_ussd
from gateway.sms_text import analyse, invite_message, opened_message
from gateway.ussd_menu import home_screen, reduce_menu
from marketplace.models import Bid, Invitation, Tender
from marketplace.services import open_due, place_bid

User = get_user_model()
pytestmark = pytest.mark.django_db


def test_bangla_sms_is_one_ucs2_part_and_omits_encoding_enum():
    body = invite_message("VN-1042", "*141#")
    profile = analyse(body)
    assert profile["encoding"] == "ucs2"
    assert profile["parts"] == 1
    assert profile["characters"] <= 70
    assert any(ord(ch) > 127 for ch in body)
    long = "অ" * 71
    assert analyse(long)["parts"] == 2
    assert analyse(long)["per_part"] == 67
    assert analyse("a" * 160)["parts"] == 1
    assert analyse("a" * 161)["parts"] == 2
    opened = opened_message("VN-1042")
    assert analyse(opened)["parts"] == 1


def test_ussd_screen_is_ascii_and_menu_can_seal_a_bid():
    dirty = guard_ussd("বিড\n1 Yes")
    assert all(ord(ch) < 128 for ch in dirty)
    viewer = {
        "open_tenders": [
            {"code": "VN-1042", "title": "MS rod", "quantity": "500", "unit": "kg", "district": "Dhaka"}
        ],
        "bids": [],
    }
    step = reduce_menu(node="home", payload={}, message="*141#", operation="mo-init", viewer=viewer)
    assert step["operation"] == "mt-cont"
    assert "VendorNest" in step["screen"]
    assert all(ord(ch) < 128 for ch in step["screen"])
    step = reduce_menu(node="home", payload={}, message="1", operation="mo-cont", viewer=viewer)
    step = reduce_menu(node=step["node"], payload=step["payload"], message="1", operation="mo-cont", viewer=viewer)
    step = reduce_menu(node=step["node"], payload=step["payload"], message="1", operation="mo-cont", viewer=viewer)
    step = reduce_menu(node=step["node"], payload=step["payload"], message="84500", operation="mo-cont", viewer=viewer)
    step = reduce_menu(node=step["node"], payload=step["payload"], message="500", operation="mo-cont", viewer=viewer)
    step = reduce_menu(node=step["node"], payload=step["payload"], message="7", operation="mo-cont", viewer=viewer)
    step = reduce_menu(node=step["node"], payload=step["payload"], message="1", operation="mo-cont", viewer=viewer)
    step = reduce_menu(node=step["node"], payload=step["payload"], message="123456", operation="mo-cont", viewer=viewer)
    assert step["effect"]["type"] == "place_bid"
    assert step["effect"]["amount"] == 84500
    assert step["operation"] == "mt-fin"
    plan = reduce_menu(node="home", payload={}, message="4", operation="mo-cont", viewer=viewer)
    plan = reduce_menu(node=plan["node"], payload={}, message="1", operation="mo-cont", viewer=viewer)
    assert plan["effect"]["type"] == "plan_interest"
    assert "No charge on USSD" in plan["screen"]
    assert all(ord(ch) < 128 for ch in home_screen())


def _people():
    buyer = User.objects.create_user("8801911000001", "demo1234", role="buyer", business_name="Nasrin School Group", district="Dhaka", can_buy=True)
    vendor = User.objects.create_user(
        "8801911000002", "demo1234", role="vendor", business_name="Rafiq Tailors", badge_trade="verified", district="Narayanganj", can_sell=True, verification="verified", badge_text="Trade licence reviewed by our team"
    )
    other = User.objects.create_user("8801911000003", "demo1234", role="vendor", business_name="Mitu Press", district="Dhaka", can_sell=True)
    SellerAccount.objects.create(user=vendor)
    SellerAccount.objects.create(user=other)
    return buyer, vendor, other


def _tender(buyer, **kwargs):
    defaults = dict(
        code="VN-1042",
        buyer=buyer,
        title="MS rod, 500 kg",
        description="Bar",
        category="materials",
        district="Dhaka",
        quantity="500",
        unit="kg",
        deadline=timezone.now() + timedelta(minutes=10),
        status=Tender.Status.OPEN,
    )
    defaults.update(kwargs)
    return Tender.objects.create(**defaults)


def _auth(user):
    token, _ = Token.objects.get_or_create(user=user)
    client = APIClient()
    client.credentials(HTTP_AUTHORIZATION=f"Token {token.key}")
    return client


def test_sealed_bid_hides_amount_until_deadline():
    buyer, vendor, other = _people()
    tender = _tender(buyer)
    Invitation.objects.create(tender=tender, vendor=vendor)
    Invitation.objects.create(tender=tender, vendor=other)
    place_bid(vendor=vendor, code="VN-1042", amount=84500, lead_days=7, channel="ussd", signature="123456")
    place_bid(vendor=other, code="VN-1042", amount=86000, lead_days=6, channel="web", signature="123456")
    buyer_api = _auth(buyer)
    body = buyer_api.get(f"/api/tenders/{tender.id}/").json()
    assert body["bid_count"] == 2
    assert body["sealed"] is True
    assert body["bids"] == []
    pdf = buyer_api.get(f"/api/tenders/{tender.id}/comparison.pdf")
    assert pdf.status_code == 403
    early = buyer_api.post(f"/api/tenders/{tender.id}/open/")
    assert early.status_code == 400
    tender.deadline = timezone.now() - timedelta(minutes=1)
    tender.save(update_fields=["deadline"])
    opened = open_due()
    assert opened == ["VN-1042"]
    tender.refresh_from_db()
    assert tender.status == Tender.Status.CLOSED
    body = buyer_api.get(f"/api/tenders/{tender.id}/").json()
    amounts = sorted(bid["amount_bdt"] for bid in body["bids"])
    assert amounts == [84500, 86000]
    pdf = buyer_api.get(f"/api/tenders/{tender.id}/comparison.pdf")
    assert pdf.status_code == 200
    assert pdf.content.startswith(b"%PDF")
    assert len(pdf.content) > 2000
    award = buyer_api.post(f"/api/tenders/{tender.id}/award/", {"bid_id": body["bids"][0]["id"], "otp": "123456"}, format="json")
    assert award.status_code == 200
    work = buyer_api.get(f"/api/tenders/{tender.id}/work-order.pdf")
    assert work.status_code == 200
    assert work.content.startswith(b"%PDF")


def test_vendor_cannot_read_another_vendors_price_while_sealed():
    buyer, vendor, other = _people()
    tender = _tender(buyer)
    Invitation.objects.create(tender=tender, vendor=vendor)
    Invitation.objects.create(tender=tender, vendor=other)
    place_bid(vendor=vendor, code="VN-1042", amount=100, lead_days=2, channel="web", signature="123456")
    place_bid(vendor=other, code="VN-1042", amount=999, lead_days=3, channel="web", signature="123456")
    body = _auth(vendor).get(f"/api/tenders/{tender.id}/").json()
    assert body["bids"] == []
    mine = _auth(vendor).get("/api/bids/").json()
    assert mine[0]["amount_bdt"] == 100
    assert mine[0]["sealed_for_buyer"] is True


def test_ussd_callback_acks_only_and_dedupes_and_sessions_expire():
    buyer, vendor, _other = _people()
    tender = _tender(buyer)
    Invitation.objects.create(tender=tender, vendor=vendor)
    raw = Client()
    payload = {
        "version": "1.0",
        "applicationId": "APP_DEMO",
        "message": "*141#",
        "requestId": "req-1",
        "sessionId": "sess-1",
        "ussdOperation": "mo-init",
        "sourceAddress": "tel:8801911000002",
        "encoding": "440",
    }
    first = raw.post("/api/applink/ussd/receive/", data=json.dumps(payload), content_type="application/json")
    assert first.status_code == 200
    assert first.json() == {"statusCode": "S1000", "statusDetail": "Success"}
    assert "VendorNest" not in first.content.decode()
    assert UssdScreen.objects.filter(session_id="sess-1").exists()
    second = raw.post("/api/applink/ussd/receive/", data=json.dumps(payload), content_type="application/json")
    assert second.status_code == 200
    assert UssdScreen.objects.filter(session_id="sess-1").count() == 1
    session = UssdSession.objects.get(session_id="sess-1")
    session.expires_at = timezone.now() - timedelta(seconds=5)
    session.save(update_fields=["expires_at"])
    expired = {
        **payload,
        "requestId": "req-2",
        "ussdOperation": "mo-cont",
        "message": "1",
    }
    raw.post("/api/applink/ussd/receive/", data=json.dumps(expired), content_type="application/json")
    last = UssdScreen.objects.filter(session_id="sess-1").order_by("-id").first()
    assert "expired" in last.message.lower()
    assert last.operation == "mt-fin"


def test_ussd_plan_does_not_create_a_charge():
    _buyer, vendor, _other = _people()
    raw = Client()

    def push(message, operation, request_id):
        raw.post(
            "/api/applink/ussd/receive/",
            data=json.dumps(
                {
                    "version": "1.0",
                    "applicationId": "APP_DEMO",
                    "message": message,
                    "requestId": request_id,
                    "sessionId": "sess-plan",
                    "ussdOperation": operation,
                    "sourceAddress": "tel:8801911000002",
                    "encoding": "440",
                }
            ),
            content_type="application/json",
        )

    push("*141#", "mo-init", "p1")
    push("4", "mo-cont", "p2")
    push("1", "mo-cont", "p3")
    assert Charge.objects.filter(user=vendor).count() == 0
    sms = SmsMessage.objects.filter(direction="mt", msisdn=vendor.phone).latest("id")
    assert "No charge yet" in sms.body
    assert analyse(sms.body)["encoding"] == "gsm7"


def test_subscription_requires_consent_and_p1003_does_not_activate():
    _buyer, vendor, _other = _people()
    api = _auth(vendor)
    wording = consent_wording("pro")
    refused = api.post("/api/billing/subscribe/", {"tier": "pro", "accept": False, "wording": wording}, format="json")
    assert refused.status_code == 400
    assert Charge.objects.count() == 0
    assert "Pilot price" in wording
    started = api.post("/api/billing/subscribe/", {"tier": "pro", "accept": True, "wording": wording}, format="json")
    assert started.status_code == 200
    assert started.json()["settled"] is True
    assert started.json()["tier"] == "pro"
    assert started.json()["amount"] == "30.00"
    vendor.seller.refresh_from_db()
    assert vendor.seller.tier == "pro"
    assert vendor.seller.status == "active"
    assert Charge.objects.filter(user=vendor).count() == 0


@override_settings(APPLINK_MODE="limited", APPLINK_WHITELIST=["8801711000099"])
def test_limited_mode_blocks_numbers_that_are_not_whitelisted():
    from gateway.client import applink_client

    result = applink_client().sms(
        {
            "version": "1.0",
            "message": "Hello",
            "destinationAddresses": ["tel:8801711000002"],
            "deliveryStatusRequest": "0",
            "encoding": "0",
        }
    )
    assert result.status_code == "E1343"


def test_referral_waives_alert_quota_and_bidding_stays_free():
    buyer, vendor, other = _people()
    first = _tender(buyer, code="VN-1")
    second = _tender(buyer, code="VN-2", title="Exercise books")
    Invitation.objects.create(tender=first, vendor=vendor)
    Invitation.objects.create(tender=second, vendor=vendor)
    place_bid(vendor=vendor, code="VN-1", amount=10, lead_days=2, channel="web", signature="123456")
    bid = place_bid(vendor=vendor, code="VN-2", amount=12, lead_days=3, channel="web", signature="123456")
    assert bid.quota_waived is False
    buyer.referred_by = other
    buyer.save(update_fields=["referred_by"])
    waived = place_bid(vendor=other, code="VN-2", amount=9, lead_days=4, channel="web", signature="123456")
    assert waived.quota_waived is True
    public = _tender(buyer, code="P201", title="Public notice")
    public.origin = "public"
    public.save(update_fields=["origin"])
    with pytest.raises(Exception) as raised:
        place_bid(vendor=vendor, code="P201", amount=5, lead_days=1, channel="web", signature="123456")
    assert raised.value.code == "public"


def test_invite_sms_is_logged_in_bangla():
    buyer, vendor, _other = _people()
    tender = _tender(buyer)
    api = _auth(buyer)
    sent = api.post(f"/api/tenders/{tender.id}/invite/", {"vendor_ids": [vendor.id]}, format="json")
    assert sent.status_code == 200
    row = sent.json()["sent"][0]
    assert row["encoding"] == "ucs2"
    assert row["parts"] == 1
    assert row["status_code"] == "S1000"
    stored = SmsMessage.objects.filter(tender_code="VN-1042").latest("id")
    assert stored.applink_encoding == ""
    assert "বিড" in stored.body


def test_caas_p1003_is_not_a_completed_charge():
    from gateway.client import applink_client

    result = applink_client().caas_debit(
        external_trx_id="vn-test-1",
        amount="99.00",
        subscriber_id="tel:8801911000002",
    )
    assert result.status_code == "P1003"
    assert result.body["requestCorrelator"]


def test_wrong_application_id_is_acked_and_ignored():
    raw = Client()
    response = raw.post(
        "/api/applink/ussd/receive/",
        data=json.dumps(
            {
                "version": "1.0",
                "applicationId": "APP_OTHER",
                "message": "*141#",
                "requestId": "nope",
                "sessionId": "nope",
                "ussdOperation": "mo-init",
                "sourceAddress": "tel:8801911000002",
                "encoding": "440",
            }
        ),
        content_type="application/json",
    )
    assert response.json()["statusCode"] == "S1000"
    assert UssdScreen.objects.count() == 0
