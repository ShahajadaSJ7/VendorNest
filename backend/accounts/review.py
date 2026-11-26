from django.conf import settings
from django.db import models


LOOKUP_URL = "https://etradelicense.gov.bd/ULicVerify"

BADGE = {
    "basic": "Phone confirmed by OTP",
    "verified": "Trade licence reviewed by our team",
    "verified_plus": "Trade licence checked against the official e-Trade License lookup",
}


class VerificationCase(models.Model):
    class Level(models.TextChoices):
        VERIFIED = "verified", "Verified"
        VERIFIED_PLUS = "verified_plus", "Verified+"

    class Status(models.TextChoices):
        PENDING = "pending", "Pending review"
        APPROVED = "approved", "Approved"
        REJECTED = "rejected", "Rejected"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="verification_cases"
    )
    level = models.CharField(max_length=16, choices=Level.choices)
    trade_license_no = models.CharField(max_length=64)
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.PENDING)
    payment_settled = models.BooleanField(default=False)
    lookup_result = models.TextField(blank=True)
    reviewer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="reviews_done",
    )
    charge = models.ForeignKey(
        "billing.Charge", null=True, blank=True, on_delete=models.SET_NULL
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.business_name} {self.level} {self.status}"


def apply_decision(case: VerificationCase, reviewer, approve: bool, lookup_result: str = "") -> None:
    if case.level == VerificationCase.Level.VERIFIED_PLUS and approve and not case.payment_settled:
        raise ValueError("Verified+ stays pending until the Applink charge settles.")
    if case.level == VerificationCase.Level.VERIFIED_PLUS and approve and not lookup_result.strip():
        raise ValueError("Record the e-Trade License lookup result before approving Verified+.")
    case.reviewer = reviewer
    case.lookup_result = lookup_result.strip()
    case.status = VerificationCase.Status.APPROVED if approve else VerificationCase.Status.REJECTED
    case.save()
    if approve:
        case.user.verification = case.level
        case.user.badge_text = BADGE[case.level]
        case.user.badge_trade = "verified"
        case.user.trade_license_no = case.trade_license_no
        case.user.save(update_fields=["verification", "badge_text", "badge_trade", "trade_license_no"])


def mark_paid(charge) -> None:
    case = VerificationCase.objects.filter(charge=charge).first()
    if case:
        case.payment_settled = True
        case.save(update_fields=["payment_settled"])
