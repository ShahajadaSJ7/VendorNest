from rest_framework.response import Response
from rest_framework.views import APIView

from accounts.models import User
from accounts.phones import PhoneError, canonical_msisdn
from accounts.views import error_response
from common import DomainError

from .models import ClientWaiver
from .plans import public_tiers
from .services import (
    cancel_plan,
    decide_waiver,
    request_waiver,
    seller_payload,
    start_subscription,
    verify_otp,
)


class TierView(APIView):
    def get(self, request):
        return Response({"tiers": public_tiers(), "current": seller_payload(request.user)})


class SubscribeView(APIView):
    def post(self, request):
        try:
            payload = start_subscription(
                request.user,
                request.data.get("tier") or "",
                bool(request.data.get("accept")),
                request.data.get("wording") or "",
            )
        except DomainError as exc:
            return error_response(exc)
        return Response(payload)


class VerifyOtpView(APIView):
    def post(self, request):
        try:
            return Response(verify_otp(request.user, request.data.get("otp") or ""))
        except DomainError as exc:
            return error_response(exc)


class CancelPlanView(APIView):
    def post(self, request):
        try:
            return Response(cancel_plan(request.user))
        except DomainError as exc:
            return error_response(exc)


class ReferralClaimView(APIView):
    """Buyer records the seller who brought them. Q8: that seller's alerts for this buyer skip the weekly quota."""

    def post(self, request):
        from accounts.models import User
        from accounts.present import user_payload

        code = (request.data.get("code") or "").strip().upper()
        seller = User.objects.filter(referral_code=code).first()
        if not seller or seller.id == request.user.id:
            return Response({"error": "code", "message": "That referral code is not a seller on VendorNest."}, status=400)
        request.user.referred_by = seller
        request.user.save(update_fields=["referred_by"])
        return Response(user_payload(request.user))


class WaiverListView(APIView):
    def get(self, request):
        rows = ClientWaiver.objects.filter(vendor=request.user) | ClientWaiver.objects.filter(buyer=request.user)
        return Response([_waiver(row, request.user) for row in rows.select_related("vendor", "buyer").distinct()])

    def post(self, request):
        try:
            phone = canonical_msisdn(request.data.get("buyer_phone") or "")
        except PhoneError as exc:
            return Response({"error": "phone", "message": str(exc)}, status=400)
        buyer = User.objects.filter(phone=phone, role=User.Role.BUYER).first()
        if not buyer:
            return Response({"error": "buyer", "message": "No buyer uses that number."}, status=404)
        try:
            waiver = request_waiver(request.user, buyer, request.data.get("note") or "")
        except DomainError as exc:
            return error_response(exc)
        return Response(_waiver(waiver, request.user), status=201)


class WaiverDecideView(APIView):
    def post(self, request, pk):
        waiver = ClientWaiver.objects.filter(pk=pk).first()
        if waiver is None:
            return Response({"error": "missing", "message": "Waiver not found."}, status=404)
        try:
            waiver = decide_waiver(waiver, request.user, request.data.get("decision") == "approve")
        except DomainError as exc:
            return error_response(exc)
        return Response(_waiver(waiver, request.user))


def _waiver(row: ClientWaiver, viewer) -> dict:
    return {
        "id": row.id,
        "vendor_id": row.vendor_id,
        "vendor": row.vendor.business_name,
        "buyer_id": row.buyer_id,
        "buyer": row.buyer.business_name,
        "note": row.note,
        "status": row.status,
        "mine": row.vendor_id == viewer.id,
    }
