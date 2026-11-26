from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from billing.later import later
from common import DomainError

from .models import User
from .phones import PhoneError, canonical_msisdn
from .present import user_payload


class LoginView(APIView):
    permission_classes = [AllowAny]
    authentication_classes = []

    def post(self, request):
        try:
            phone = canonical_msisdn(request.data.get("phone", ""))
        except PhoneError as exc:
            return Response({"error": "phone", "message": str(exc)}, status=400)
        user = authenticate(request, username=phone, password=request.data.get("password") or "")
        if not user:
            return Response({"error": "auth", "message": "That phone and password do not match."}, status=400)
        token, _ = Token.objects.get_or_create(user=user)
        return Response({"token": token.key, "user": user_payload(user)})


class OtpLoginView(APIView):
    """Phone plus a signing code. Mock mode accepts DEMO_OTP and shows it once.

    Q1: this is an app-side code, not Applink /otp/request, which would register
    a subscription.
    """

    permission_classes = [AllowAny]
    authentication_classes = []

    def post(self, request):
        from django.conf import settings

        from accounts.signing import accept_code

        try:
            phone = canonical_msisdn(request.data.get("phone", ""))
        except PhoneError as exc:
            return Response({"error": "phone", "message": str(exc)}, status=400)
        if request.data.get("step") == "request":
            payload = {"sent": True}
            if settings.APPLINK_MODE == "mock":
                payload["mock_otp"] = settings.DEMO_OTP
                payload["label"] = "Sandbox signing code. Not an Applink subscription OTP."
            return Response(payload)
        try:
            accept_code(request.data.get("otp"), "login")
        except DomainError as exc:
            return error_response(exc)
        user = User.objects.filter(phone=phone).first()
        if user is None:
            user = User.objects.create_user(
                phone,
                None,
                role=User.Role.VENDOR,
                business_name=(request.data.get("business_name") or "New business")[:160],
                can_sell=True,
                can_buy=bool(request.data.get("can_buy")),
                district=(request.data.get("district") or "")[:64],
                category=(request.data.get("category") or "")[:32],
            )
        token, _ = Token.objects.get_or_create(user=user)
        return Response({"token": token.key, "user": user_payload(user)})


class MeView(APIView):
    def get(self, request):
        return Response(user_payload(request.user))


class VendorListView(APIView):
    def get(self, request):
        if request.user.role != User.Role.BUYER and not request.user.is_staff:
            return Response({"error": "role", "message": "Only a buyer can browse vendors."}, status=403)
        rows = []
        for vendor in User.objects.filter(role=User.Role.VENDOR).order_by("business_name"):
            seller = getattr(vendor, "seller", None)
            rows.append(
                {
                    "id": vendor.id,
                    "business_name": vendor.business_name,
                    "business_name_bn": vendor.business_name_bn,
                    "district": vendor.district,
                    "badge_phone": vendor.badge_phone,
                    "badge_trade": vendor.badge_trade,
                    "tier": seller.tier if seller and seller.status == "active" else "free",
                }
            )
        return Response(rows)


class VerificationRequestView(APIView):
    def post(self, request):
        user = request.user
        if not (user.can_sell or user.role == User.Role.VENDOR):
            return Response({"error": "role", "message": "Only a seller can request a badge."}, status=403)
        license_no = (request.data.get("trade_license_no") or "").strip()
        if len(license_no) < 4:
            return Response({"error": "license", "message": "Enter the trade licence number."}, status=400)
        from accounts.review import VerificationCase

        VerificationCase.objects.create(
            user=user,
            level=VerificationCase.Level.VERIFIED,
            trade_license_no=license_no[:64],
            payment_settled=True,
        )
        return Response(user_payload(user))


class VerificationQueueView(APIView):
    def get(self, request):
        if not request.user.is_staff:
            return Response({"error": "forbidden", "message": "Staff only."}, status=403)
        pending = User.objects.filter(badge_trade=User.TradeBadge.PENDING)
        return Response(
            [
                {
                    "id": user.id,
                    "business_name": user.business_name,
                    "district": user.district,
                    "trade_license_no": user.trade_license_no,
                }
                for user in pending
            ]
        )


class VerificationDecideView(APIView):
    def post(self, request, user_id):
        if not request.user.is_staff:
            return Response({"error": "forbidden", "message": "Staff only."}, status=403)
        try:
            vendor = User.objects.get(pk=user_id, role=User.Role.VENDOR)
        except User.DoesNotExist:
            return Response({"error": "missing", "message": "Vendor not found."}, status=404)
        decision = request.data.get("decision")
        if decision not in (User.TradeBadge.VERIFIED, User.TradeBadge.REJECTED):
            return Response({"error": "decision", "message": "Choose verified or rejected."}, status=400)
        vendor.badge_trade = decision
        vendor.save(update_fields=["badge_trade"])
        return Response(user_payload(vendor))


class VerifiedPlusView(APIView):
    def post(self, request):
        from billing.products import start_verified_plus, verified_plus_wording

        try:
            return Response(
                start_verified_plus(
                    request.user,
                    request.data.get("trade_license_no") or "",
                    bool(request.data.get("accept")),
                    request.data.get("wording") or verified_plus_wording(),
                )
            )
        except DomainError as exc:
            return error_response(exc)


class NidStubView(APIView):
    def post(self, request):
        return Response(
            later(
                "nid-verification",
                "Would submit the vendor's identity to a NID provider. Not part of the MVP.",
            )
        )


def error_response(exc: DomainError) -> Response:
    return Response({"error": exc.code, "message": exc.message}, status=exc.status)
