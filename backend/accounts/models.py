from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.db import models


class UserManager(BaseUserManager):
    use_in_migrations = True

    def create_user(self, phone, password=None, **extra):
        if not phone:
            raise ValueError("A phone number is required.")
        user = self.model(phone=phone, **extra)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, phone, password=None, **extra):
        extra.setdefault("is_staff", True)
        extra.setdefault("is_superuser", True)
        extra.setdefault("role", User.Role.STAFF)
        return self.create_user(phone, password, **extra)


class User(AbstractUser):
    class Role(models.TextChoices):
        BUYER = "buyer", "Buyer"
        VENDOR = "vendor", "Vendor"
        STAFF = "staff", "Staff"

    class TradeBadge(models.TextChoices):
        NONE = "none", "None"
        PENDING = "pending", "Pending"
        VERIFIED = "verified", "Verified"
        REJECTED = "rejected", "Rejected"

    username = None
    phone = models.CharField(max_length=15, unique=True)
    role = models.CharField(max_length=16, choices=Role.choices)
    business_name = models.CharField(max_length=160)
    business_name_bn = models.CharField(max_length=160, blank=True)
    district = models.CharField(max_length=64, blank=True)
    trade_license_no = models.CharField(max_length=64, blank=True)
    # Phone badge means the account phone was entered by the operator in the
    # demo seed, or confirmed at registration. There is no live OTP login.
    badge_phone = models.BooleanField(default=True)
    badge_trade = models.CharField(
        max_length=16, choices=TradeBadge.choices, default=TradeBadge.NONE
    )
    # One business can buy and sell. USSD-origin accounts start as sellers.
    can_buy = models.BooleanField(default=False)
    can_sell = models.BooleanField(default=False)
    verification = models.CharField(max_length=16, default="basic")
    badge_text = models.CharField(max_length=160, default="Phone confirmed by OTP")
    category = models.CharField(max_length=32, blank=True)
    referral_code = models.CharField(max_length=12, blank=True, null=True, unique=True)
    referred_by = models.ForeignKey(
        "self", null=True, blank=True, on_delete=models.SET_NULL, related_name="referrals"
    )
    operator = models.CharField(max_length=16, blank=True)
    rating = models.DecimalField(max_digits=3, decimal_places=1, default=0)
    completed_jobs = models.PositiveIntegerField(default=0)
    is_anchor = models.BooleanField(default=False)

    USERNAME_FIELD = "phone"
    REQUIRED_FIELDS = []
    objects = UserManager()

    def __str__(self):
        return f"{self.business_name} ({self.phone})"


from accounts.review import VerificationCase  # noqa: E402,F401  registers the review queue
