import pytest
from django.contrib.auth import get_user_model
from rest_framework.authtoken.models import Token
from rest_framework.test import APIClient

from accounts.review import VerificationCase, apply_decision
from billing.models import Charge
from billing.products import featured_wording, start_featured, start_verified_plus, verified_plus_wording
from marketplace.models import Bid, Tender
from marketplace.scoring import rank_bids
from marketplace.services import award, open_tender, place_bid

User = get_user_model()
pytestmark = pytest.mark.django_db


def _user(phone, **extra):
    defaults = dict(role="vendor", business_name=phone, can_sell=True, district="Dhaka", category="printing")
    defaults.update(extra)
    return User.objects.create_user(phone, "demo1234", **defaults)


def _client(user):
    token, _ = Token.objects.get_or_create(user=user)
    client = APIClient()
    client.credentials(HTTP_AUTHORIZATION=f"Token {token.key}")
    return client


def test_both_sides_rate_and_best_overall_uses_the_stars():
    from django.utils import timezone
    from datetime import timedelta

    buyer = _user("8801911000081", role="buyer", can_buy=True, can_sell=False, business_name="Buyer")
    strong = _user("8801911000082", business_name="Strong", verification="verified")
    weak = _user("8801911000083", business_name="Weak")
    tender = Tender.objects.create(
        code="T501", buyer=buyer, title="Books", category="printing", district="Dhaka",
        quantity=10, unit="piece", deadline=timezone.now() + timedelta(hours=1),
    )
    place_bid(vendor=strong, code="T501", amount=100, lead_days=5, channel="web", signature="123456")
    place_bid(vendor=weak, code="T501", amount=100, lead_days=5, channel="web", signature="123456")
    tender.deadline = timezone.now() - timedelta(minutes=1)
    tender.save(update_fields=["deadline"])
    open_tender(tender)
    tender.refresh_from_db()
    winning = tender.bids.get(vendor=strong)
    award(tender, winning.id, buyer, "123456")
    api_buyer = _client(buyer)
    api_seller = _client(strong)
    assert api_buyer.post(f"/api/tenders/{tender.id}/complete/", {"otp": "123456"}, format="json").status_code == 200
    done = api_seller.post(f"/api/tenders/{tender.id}/complete/", {"otp": "123456"}, format="json").json()
    assert done["status"] == "completed"
    assert api_buyer.post(f"/api/tenders/{tender.id}/rate/", {"stars": 5, "comment": "Good"}, format="json").status_code == 200
    assert api_seller.post(f"/api/tenders/{tender.id}/rate/", {"stars": 4, "comment": "Clear brief"}, format="json").status_code == 200
    strong.refresh_from_db()
    assert strong.completed_jobs == 1
    assert float(strong.rating) == 5
    ranked = rank_bids(list(tender.bids.select_related("vendor")), "best")
    assert ranked[0]["bid"].vendor_id == strong.id
    assert "5.0 stars" in ranked[0]["reason"]


def test_featured_boost_stays_off_until_the_charge_settles():
    from django.utils import timezone
    from datetime import timedelta

    buyer = _user("8801911000091", role="buyer", can_buy=True, can_sell=False, is_anchor=True, business_name="Anchor")
    tender = Tender.objects.create(
        code="T502", buyer=buyer, title="Signs", category="printing", district="Dhaka",
        quantity=1, unit="lot", deadline=timezone.now() + timedelta(days=2),
    )
    started = start_featured(buyer, tender, True, featured_wording())
    assert started["status_code"] == "P1003"
    assert started["settled"] is False
    tender.refresh_from_db()
    assert tender.boosted is False
    client = _client(buyer)
    settled = client.post("/api/billing/verify-otp/", {"otp": "123456"}, format="json")
    assert settled.status_code == 200
    assert settled.json()["settled"] is True
    tender.refresh_from_db()
    assert tender.boosted is True
    assert Charge.objects.get(purpose="featured").status == "settled"


def test_anchor_verified_reach_is_free_three_times_then_charged():
    from django.utils import timezone
    from datetime import timedelta

    buyer = _user("8801911000092", role="buyer", can_buy=True, can_sell=False, is_anchor=True, business_name="Anchor")
    client = _client(buyer)
    for index in range(3):
        tender = Tender.objects.create(
            code=f"T6{index}", buyer=buyer, title="Reach", category="printing", district="Dhaka",
            quantity=1, unit="lot", deadline=timezone.now() + timedelta(days=3),
        )
        body = client.post(f"/api/tenders/{tender.id}/verified-reach/", {"accept": True}, format="json").json()
        assert body["free_anchor"] is True
    paid = Tender.objects.create(
        code="T64", buyer=buyer, title="Paid reach", category="printing", district="Dhaka",
        quantity=1, unit="lot", deadline=timezone.now() + timedelta(days=3),
    )
    charged = client.post(f"/api/tenders/{paid.id}/verified-reach/", {"accept": True}, format="json").json()
    assert charged["status_code"] == "P1003"
    assert charged["settled"] is False


def test_verified_plus_waits_for_payment_and_the_admin_queue():
    seller = _user("8801911000093", business_name="Queue seller")
    started = start_verified_plus(seller, "TL-88", True, verified_plus_wording())
    assert started["status_code"] == "P1003"
    case = VerificationCase.objects.get(user=seller)
    assert case.payment_settled is False
    staff = _user("8801911000099", role="staff", is_staff=True, is_superuser=True, can_sell=False, business_name="Desk")
    with pytest.raises(ValueError):
        apply_decision(case, staff, True, "Looked up")
    client = _client(seller)
    assert client.post("/api/billing/verify-otp/", {"otp": "123456"}, format="json").json()["settled"] is True
    case.refresh_from_db()
    assert case.payment_settled is True
    seller.refresh_from_db()
    assert seller.verification == "basic"
    apply_decision(case, staff, True, "Matched the official lookup.")
    seller.refresh_from_db()
    assert seller.verification == "verified_plus"
    assert "official e-Trade License lookup" in seller.badge_text
