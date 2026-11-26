from django.conf import settings
from django.db import models


class Tender(models.Model):
    class Status(models.TextChoices):
        DRAFT = "draft", "Draft"
        OPEN = "open", "Open"
        CLOSED = "closed", "Closed"
        AWARDED = "awarded", "Awarded"
        COMPLETED = "completed", "Completed"
        CANCELLED = "cancelled", "Cancelled"

    class Origin(models.TextChoices):
        PRIVATE = "private", "Private"
        PUBLIC = "public", "Public notice"

    code = models.CharField(max_length=16, unique=True)
    buyer = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="tenders"
    )
    title = models.CharField(max_length=80)
    title_bn = models.CharField(max_length=120, blank=True)
    description = models.TextField(blank=True)
    category = models.CharField(max_length=32)
    district = models.CharField(max_length=64)
    quantity = models.DecimalField(max_digits=12, decimal_places=2)
    unit = models.CharField(max_length=24)
    deadline = models.DateTimeField()
    delivery_window = models.CharField(max_length=80, blank=True)
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.OPEN)
    origin = models.CharField(max_length=16, choices=Origin.choices, default=Origin.PRIVATE)
    source_name = models.CharField(max_length=120, blank=True)
    source_url = models.URLField(blank=True)
    opened_at = models.DateTimeField(null=True, blank=True)
    opening_snapshot = models.JSONField(null=True, blank=True)
    boosted = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.code


class Invitation(models.Model):
    tender = models.ForeignKey(Tender, on_delete=models.CASCADE, related_name="invitations")
    vendor = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="invitations"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["tender", "vendor"], name="uniq_invite")
        ]


class Bid(models.Model):
    class Channel(models.TextChoices):
        WEB = "web", "Web"
        USSD = "ussd", "USSD"

    tender = models.ForeignKey(Tender, on_delete=models.CASCADE, related_name="bids")
    vendor = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="bids"
    )
    amount_bdt = models.PositiveIntegerField()
    lead_days = models.PositiveSmallIntegerField()
    quantity = models.PositiveIntegerField(default=1)
    note = models.CharField(max_length=280, blank=True)
    channel = models.CharField(max_length=8, choices=Channel.choices)
    waiver_applied = models.BooleanField(default=False)
    version = models.PositiveIntegerField(default=1)
    signature_ref = models.CharField(max_length=40, blank=True)
    invited = models.BooleanField(default=False)
    quota_waived = models.BooleanField(default=False)
    joint = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["tender", "vendor"], name="uniq_bid")
        ]
        ordering = ["amount_bdt", "lead_days", "id"]


class JointPartner(models.Model):
    bid = models.ForeignKey(Bid, on_delete=models.CASCADE, related_name="partners")
    phone = models.CharField(max_length=15)
    confirmed = models.BooleanField(default=False)


class WorkOrder(models.Model):
    tender = models.OneToOneField(Tender, on_delete=models.CASCADE, related_name="work_order")
    bid = models.ForeignKey(Bid, on_delete=models.PROTECT, related_name="work_orders")
    reference = models.CharField(max_length=24, unique=True)
    awarded_at = models.DateTimeField(auto_now_add=True)
    buyer_confirmed = models.BooleanField(default=False)
    seller_confirmed = models.BooleanField(default=False)
    jobs_counted = models.BooleanField(default=False)


class Rating(models.Model):
    tender = models.ForeignKey(Tender, on_delete=models.CASCADE, related_name="ratings")
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="ratings_given"
    )
    subject = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="ratings_received"
    )
    stars = models.PositiveSmallIntegerField()
    comment = models.CharField(max_length=280, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["tender", "author"], name="uniq_rating_author")
        ]


class Boost(models.Model):
    class Kind(models.TextChoices):
        FEATURED = "featured", "Featured boost"
        VERIFIED_REACH = "verified_reach", "Verified reach"

    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        PAID = "paid", "Paid"
        FREE = "free", "Free anchor"

    tender = models.ForeignKey(Tender, on_delete=models.CASCADE, related_name="boosts")
    kind = models.CharField(max_length=24, choices=Kind.choices)
    amount = models.CharField(max_length=16, blank=True)
    price_label = models.CharField(max_length=80)
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.PENDING)
    charge = models.ForeignKey(
        "billing.Charge", null=True, blank=True, on_delete=models.SET_NULL
    )
    created_at = models.DateTimeField(auto_now_add=True)
