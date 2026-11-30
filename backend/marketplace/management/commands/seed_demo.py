from datetime import timedelta

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.utils import timezone

from billing.models import SellerAccount
from gateway.models import SmsMessage
from gateway.sms_text import invite_message, welcome_message
from marketplace.models import Bid, Invitation, Rating, Tender, WorkOrder

User = get_user_model()
PASSWORD = "demo1234"


class Command(BaseCommand):
    help = "Create the five-minute demo seats, tenders and one opened comparison."

    def handle(self, *args, **options):
        now = timezone.now()
        rahim = _user(
            "8801911000001",
            User.Role.BUYER,
            "Nasrin School Group",
            "নাসরিন স্কুল গ্রুপ",
            "Dhaka",
            "basic",
            False,
            can_buy=True,
            category="stationery",
            anchor=True,
        )
        karim = _user(
            "8801911000002",
            User.Role.VENDOR,
            "Rafiq Tailors",
            "রফিক টেইলার্স",
            "Narayanganj",
            "verified",
            False,
            can_sell=True,
            category="tailoring",
            referral="RAFIQ",
        )
        nusrat = _user(
            "8801911000003",
            User.Role.VENDOR,
            "Mitu Press",
            "মিতু প্রেস",
            "Dhaka",
            "basic",
            False,
            can_sell=True,
            category="printing",
        )
        hasan = _user(
            "8801911000004",
            User.Role.VENDOR,
            "Hasan Packaging",
            "হাসান প্যাকেজিং",
            "Narayanganj",
            "basic",
            False,
            can_sell=True,
            category="packaging",
            referral="HASAN",
        )
        _user(
            "8801911000009",
            User.Role.STAFF,
            "VendorNest desk",
            "",
            "Dhaka",
            "basic",
            True,
        )
        school = _user(
            "8801911000011",
            User.Role.BUYER,
            "Chattogram Coaching",
            "চট্টগ্রাম কোচিং",
            "Chattogram",
            "basic",
            False,
            can_buy=True,
            category="education",
        )
        press = _user(
            "8801911000012",
            User.Role.VENDOR,
            "Sylhet Print House",
            "সিলেট প্রিন্ট হাউস",
            "Sylhet",
            "verified",
            False,
            can_sell=True,
            category="printing",
        )
        for vendor in (karim, nusrat, hasan, press):
            SellerAccount.objects.get_or_create(user=vendor)
        SellerAccount.objects.filter(user=karim).update(
            tier="pro",
            status="active",
            applink_subscription_status="REGISTERED",
        )

        rod = _tender(
            code="T104",
            buyer=rahim,
            title="2000 school shirts",
            title_bn="২০০০ স্কুল শার্ট",
            description="White school shirts for a Dhaka school group. Delivery to Dhanmondi.",
            category="tailoring",
            district="Narayanganj",
            quantity="2000",
            unit="piece",
            deadline=now + timedelta(minutes=8),
            status=Tender.Status.OPEN,
            opened_at=None,
        )
        cement = _tender(
            code="T098",
            buyer=rahim,
            title="5000 exercise books",
            title_bn="৫০০০ খাতা",
            description="Ruled exercise books, 120 pages, for the same school group.",
            category="printing",
            district="Dhaka",
            quantity="5000",
            unit="piece",
            deadline=now - timedelta(days=1),
            status=Tender.Status.CLOSED,
            opened_at=now - timedelta(hours=23),
        )
        if cement.status != Tender.Status.AWARDED:
            cement.status = Tender.Status.CLOSED
            cement.deadline = now - timedelta(days=1)
            cement.opened_at = cement.opened_at or (now - timedelta(hours=23))
            cement.save()
            Bid.objects.update_or_create(
                tender=cement,
                vendor=karim,
                defaults={
                    "amount_bdt": 184000,
                    "lead_days": 5,
                    "note": "Includes unloading at Agrabad.",
                    "channel": Bid.Channel.WEB,
                },
            )
            Bid.objects.update_or_create(
                tender=cement,
                vendor=nusrat,
                defaults={
                    "amount_bdt": 191500,
                    "lead_days": 4,
                    "note": "Mill gate delivery.",
                    "channel": Bid.Channel.USSD,
                },
            )
        _public_notices(rahim, now)
        if rod.status == Tender.Status.OPEN:
            rod.deadline = now + timedelta(minutes=8)
            rod.save(update_fields=["deadline"])
        for tender in (rod, cement):
            for vendor in (karim, nusrat, hasan):
                Invitation.objects.get_or_create(tender=tender, vendor=vendor)
        _demo_sms(cement, (karim, nusrat, hasan))
        _history(now, rahim, school, karim, nusrat, hasan, press)
        self.stdout.write("Demo ready. Password demo1234. Sandbox signing code 123456.")


def _user(phone, role, name, name_bn, district, verification, staff, can_buy=False, can_sell=False, category="", referral="", anchor=False):
    user, _ = User.objects.get_or_create(
        phone=phone,
        defaults={
            "role": role,
            "business_name": name,
            "business_name_bn": name_bn,
            "district": district,
            "badge_trade": "verified" if verification == "verified" else "none",
            "verification": verification,
            "can_buy": can_buy,
            "can_sell": can_sell,
            "category": category,
            "referral_code": referral or None,
            "is_staff": staff,
        },
    )
    user.role = role
    user.business_name = name
    user.business_name_bn = name_bn
    user.district = district
    user.badge_trade = "verified" if verification == "verified" else "none"
    user.verification = verification
    user.badge_text = {
        "basic": "Phone confirmed by OTP",
        "verified": "Trade licence reviewed by our team",
        "verified_plus": "Trade licence checked against the official e-Trade License lookup",
    }[verification]
    user.can_buy = can_buy
    user.can_sell = can_sell
    user.category = category
    user.referral_code = referral or None
    from gateway.routing import operator_of

    user.operator = operator_of(phone)
    user.badge_phone = True
    user.is_staff = staff
    user.is_superuser = staff
    user.is_anchor = anchor
    user.set_password(PASSWORD)
    user.save()
    return user


def _tender(code, **fields):
    tender, created = Tender.objects.get_or_create(code=code, defaults=fields)
    if created:
        return tender
    if tender.status == Tender.Status.AWARDED:
        return tender
    return tender


def _public_notices(buyer, now):
    notices = [
        ("P201", "Office stationery supply", "TenderBazar", "https://www.tenderbazar.com/", "stationery", "Dhaka"),
        ("P202", "School book printing", "TenderBazar", "https://www.tenderbazar.com/", "printing", "Dhaka"),
        ("P203", "Uniform tailoring, Narayanganj", "e-GP public notice", "https://www.eprocure.gov.bd/", "tailoring", "Narayanganj"),
        ("P204", "Packaging cartons", "Alltender", "https://alltender.com/", "packaging", "Dhaka"),
    ]
    for code, title, source, url, category, district in notices:
        Tender.objects.get_or_create(
            code=code,
            defaults={
                "buyer": buyer,
                "title": title,
                "description": "Seeded public notice. Demo data. Not biddable on VendorNest.",
                "category": category,
                "district": district,
                "quantity": "1",
                "unit": "lot",
                "deadline": now + timedelta(days=14),
                "status": Tender.Status.OPEN,
                "origin": Tender.Origin.PUBLIC,
                "source_name": source,
                "source_url": url,
            },
        )


def _history(now, rahim, school, karim, nusrat, hasan, press):
    """Past tenders so the desks have months, wins and spend on a fresh database."""
    stories = [
        ("H241", rahim, "Lab coats, 400", "tailoring", "Dhaka", 120, karim, 96000, nusrat, 101000, "awarded"),
        ("H242", rahim, "Report cards, 8000", "printing", "Dhaka", 90, nusrat, 64000, press, 69000, "completed"),
        ("H243", school, "Answer scripts, 12000", "printing", "Chattogram", 60, press, 88000, nusrat, 91000, "completed"),
        ("H244", rahim, "Sports kits, 300", "tailoring", "Narayanganj", 35, karim, 150000, hasan, 158000, "awarded"),
        ("H245", school, "File covers, 5000", "packaging", "Chattogram", 20, hasan, 42000, karim, 45000, "closed"),
        ("H246", rahim, "Diary notebooks, 1500", "printing", "Dhaka", 5, nusrat, 54000, press, 56000, "open"),
    ]
    for code, buyer, title, category, district, days_ago, winner, win_amount, other, other_amount, status in stories:
        when = now - timedelta(days=days_ago)
        tender, _ = Tender.objects.get_or_create(
            code=code,
            defaults={
                "buyer": buyer,
                "title": title,
                "description": "Seeded history so the desk charts are not empty.",
                "category": category,
                "district": district,
                "quantity": "100",
                "unit": "lot",
                "deadline": when + timedelta(days=7),
                "status": Tender.Status.OPEN,
                "origin": Tender.Origin.PRIVATE,
            },
        )
        if tender.status in (Tender.Status.AWARDED, Tender.Status.COMPLETED):
            continue
        Tender.objects.filter(pk=tender.pk).update(created_at=when, deadline=when + timedelta(days=7))
        for vendor in (winner, other):
            Invitation.objects.get_or_create(tender=tender, vendor=vendor)
        first = _bid(tender, winner, win_amount, 6, Bid.Channel.WEB, when)
        second = _bid(tender, other, other_amount, 8, Bid.Channel.USSD, when + timedelta(hours=5))
        if status == "open":
            Tender.objects.filter(pk=tender.pk).update(
                status=Tender.Status.OPEN,
                deadline=now + timedelta(days=6),
            )
            continue
        Tender.objects.filter(pk=tender.pk).update(
            status=Tender.Status.CLOSED,
            opened_at=when + timedelta(days=7),
            deadline=when + timedelta(days=7),
        )
        tender.refresh_from_db()
        if status == "closed":
            continue
        order, _ = WorkOrder.objects.get_or_create(
            tender=tender,
            defaults={"bid": first, "reference": f"WO-{code}"},
        )
        WorkOrder.objects.filter(pk=order.pk).update(awarded_at=when + timedelta(days=8))
        tender.status = Tender.Status.AWARDED
        tender.save(update_fields=["status"])
        if status == "completed":
            tender.status = Tender.Status.COMPLETED
            tender.save(update_fields=["status"])
            order.buyer_confirmed = True
            order.seller_confirmed = True
            order.jobs_counted = True
            order.save(update_fields=["buyer_confirmed", "seller_confirmed", "jobs_counted"])
            Rating.objects.get_or_create(
                tender=tender,
                author=buyer,
                defaults={"subject": winner, "stars": 5, "comment": "Delivered on the agreed day."},
            )
            Rating.objects.get_or_create(
                tender=tender,
                author=winner,
                defaults={"subject": buyer, "stars": 4, "comment": "Clear specification."},
            )
            winner.completed_jobs = WorkOrder.objects.filter(bid__vendor=winner, tender__status=Tender.Status.COMPLETED).count()
            winner.save(update_fields=["completed_jobs"])
        _ = second
    welcome = welcome_message("*213*847#", "21213")
    SmsMessage.objects.get_or_create(
        demo_key="seed-welcome-rafiq",
        defaults={
            "direction": "mt",
            "msisdn": karim.phone,
            "body": welcome,
            "encoding_label": "gsm7",
            "characters": len(welcome),
            "parts": 1,
            "status_code": "S1000",
            "status_detail": "Success.",
            "request_id": "seed-welcome-rafiq",
        },
    )


def _bid(tender, vendor, amount, days, channel, when):
    bid, _ = Bid.objects.get_or_create(
        tender=tender,
        vendor=vendor,
        defaults={
            "amount_bdt": amount,
            "lead_days": days,
            "channel": channel,
            "invited": True,
            "signature_ref": "123456",
        },
    )
    Bid.objects.filter(pk=bid.pk).update(created_at=when, updated_at=when)
    return bid


def _demo_sms(tender, vendors):
    from django.conf import settings

    body = invite_message(tender.code, settings.APPLINK_USSD_CODE)
    for vendor in vendors:
        SmsMessage.objects.get_or_create(
            demo_key=f"seed-{tender.code}-{vendor.phone}",
            defaults={
                "direction": "mt",
                "msisdn": vendor.phone,
                "body": body,
                "encoding_label": "ucs2",
                "characters": len(body),
                "parts": 1,
                "status_code": "S1000",
                "status_detail": "Success.",
                "tender_code": tender.code,
                "request_id": f"seed-{vendor.phone}",
            },
        )
