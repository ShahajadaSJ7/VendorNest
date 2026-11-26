from django.conf import settings
from django.db import models


class SellerAccount(models.Model):
    """Local mirror of a vendor's plan. Entitlement changes only when a charge
    settles, or when a bring-your-client waiver is approved. A subscription
    notification alone does not unlock a paid tier.
    """

    class Tier(models.TextChoices):
        FREE = "free", "Free"
        PRO = "pro", "Pro"
        PRO_PLUS = "pro_plus", "Pro+"

    class Status(models.TextChoices):
        NONE = "none", "None"
        OTP_PENDING = "otp_pending", "OTP pending"
        ACTIVE = "active", "Active"
        FAILED = "failed", "Failed"

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="seller"
    )
    tier = models.CharField(max_length=16, choices=Tier.choices, default=Tier.FREE)
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.NONE)
    applink_subscription_status = models.CharField(max_length=32, blank=True)
    updated_at = models.DateTimeField(auto_now=True)


class ConsentLog(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    tier = models.CharField(max_length=16)
    amount = models.CharField(max_length=16)
    currency = models.CharField(max_length=8, default="BDT")
    frequency = models.CharField(max_length=16)
    wording = models.TextField()
    channel = models.CharField(max_length=16, default="web")
    created_at = models.DateTimeField(auto_now_add=True)


class Charge(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        OTP_PENDING = "otp_pending", "OTP pending"
        SETTLED = "settled", "Settled"
        FAILED = "failed", "Failed"

    class Purpose(models.TextChoices):
        PLAN = "plan", "Plan"
        VERIFIED_PLUS = "verified_plus", "Verified+"
        FEATURED = "featured", "Featured boost"
        VERIFIED_REACH = "verified_reach", "Verified reach"

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    external_trx_id = models.CharField(max_length=40, unique=True)
    purpose = models.CharField(max_length=24, choices=Purpose.choices, default=Purpose.PLAN)
    tier = models.CharField(max_length=16, blank=True)
    amount = models.CharField(max_length=16)
    currency = models.CharField(max_length=8, default="BDT")
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.PENDING)
    request_correlator = models.CharField(max_length=64, blank=True)
    paid_amount = models.CharField(max_length=16, blank=True)
    balance_due = models.CharField(max_length=16, blank=True)
    consent = models.ForeignKey(ConsentLog, null=True, on_delete=models.PROTECT)
    created_at = models.DateTimeField(auto_now_add=True)


class ClientWaiver(models.Model):
    class Status(models.TextChoices):
        REQUESTED = "requested", "Requested"
        APPROVED = "approved", "Approved"
        REJECTED = "rejected", "Rejected"

    vendor = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="waivers_out"
    )
    buyer = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="waivers_in"
    )
    note = models.CharField(max_length=280, blank=True)
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.REQUESTED)
    created_at = models.DateTimeField(auto_now_add=True)
    decided_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["vendor", "buyer"], name="uniq_waiver_pair")
        ]
