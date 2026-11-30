from django.conf import settings
from django.http import HttpResponse
from django.utils.dateparse import parse_datetime
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from accounts.models import User
from accounts.views import error_response
from common import DomainError
from gateway.outbound import send_sms
from gateway.sms_text import invite_message

from .desk import desk_for
from .models import Bid, Tender
from .present import bid_payload, tender_payload
from .services import award, commercial_visible, next_code, open_tender, place_bid, validate_new_tender
from .pdfs import comparison_pdf, work_order_pdf


class HealthView(APIView):
    permission_classes = [AllowAny]
    authentication_classes = []

    def get(self, request):
        return Response(
            {
                "status": "ok",
                "service": "VendorNest",
                "applink_mode": settings.APPLINK_MODE,
                "ussd_code": settings.APPLINK_USSD_CODE,
                "simulator": settings.APPLINK_MODE != "live",
            }
        )


class DashboardView(APIView):
    def get(self, request):
        return Response(desk_for(request.user))


class TenderListView(APIView):
    def get(self, request):
        user = request.user
        if user.can_buy or user.role == User.Role.BUYER:
            rows = Tender.objects.filter(buyer=user)
        elif user.can_sell or user.role == User.Role.VENDOR:
            rows = Tender.objects.filter(invitations__vendor=user).distinct()
        else:
            rows = Tender.objects.all()
        return Response([tender_payload(tender, user) for tender in rows.select_related("buyer")])

    def post(self, request):
        if not (request.user.can_buy or request.user.role == User.Role.BUYER):
            return Response({"error": "role", "message": "Turn on buying for this business before you post."}, status=403)
        payload = dict(request.data)
        if isinstance(payload.get("deadline"), str):
            parsed = parse_datetime(payload["deadline"])
            if parsed is None:
                return Response({"error": "deadline", "message": "Use a valid date and time."}, status=400)
            payload["deadline"] = parsed
        try:
            clean = validate_new_tender(payload)
        except DomainError as exc:
            return error_response(exc)
        tender = Tender.objects.create(code=next_code(), buyer=request.user, status=Tender.Status.OPEN, **clean)
        return Response(tender_payload(tender, request.user), status=201)


class TenderDetailView(APIView):
    def get(self, request, pk):
        tender = _visible(request.user, pk)
        if tender is None:
            return Response({"error": "missing", "message": "Tender not found."}, status=404)
        return Response(tender_payload(tender, request.user))


class InviteView(APIView):
    def post(self, request, pk):
        tender = _owned(request.user, pk)
        if tender is None:
            return Response({"error": "missing", "message": "Tender not found."}, status=404)
        if tender.status != Tender.Status.OPEN:
            return Response({"error": "closed", "message": "Invites close when bids are opened."}, status=400)
        ids = request.data.get("vendor_ids") or []
        sent = []
        vendors = User.objects.filter(id__in=ids, role=User.Role.VENDOR)
        for vendor in vendors:
            tender.invitations.get_or_create(vendor=vendor)
            body = invite_message(tender.code, settings.APPLINK_USSD_CODE)
            sms = send_sms(msisdn=vendor.phone, message=body, tender_code=tender.code)
            sent.append(
                {
                    "vendor_id": vendor.id,
                    "business_name": vendor.business_name,
                    "message": body,
                    "parts": sms.parts,
                    "encoding": sms.encoding_label,
                    "status_code": sms.status_code,
                }
            )
        return Response({"sent": sent, "tender": tender_payload(tender, request.user)})


class OpenBidsView(APIView):
    def post(self, request, pk):
        tender = _owned(request.user, pk)
        if tender is None:
            return Response({"error": "missing", "message": "Tender not found."}, status=404)
        was_open = tender.status == Tender.Status.OPEN
        try:
            tender = open_tender(tender)
        except DomainError as exc:
            return error_response(exc)
        if was_open and tender.status == Tender.Status.CLOSED:
            from marketplace.services import _notify_opened

            _notify_opened(tender)
        return Response(tender_payload(tender, request.user))


class AwardView(APIView):
    def post(self, request, pk):
        tender = _owned(request.user, pk)
        if tender is None:
            return Response({"error": "missing", "message": "Tender not found."}, status=404)
        try:
            award(tender, int(request.data.get("bid_id")), request.user, request.data.get("otp") or "")
        except (DomainError, TypeError, ValueError) as exc:
            if isinstance(exc, DomainError):
                return error_response(exc)
            return Response({"error": "bid", "message": "Choose a bid."}, status=400)
        tender.refresh_from_db()
        return Response(tender_payload(tender, request.user))


class ComparisonPdfView(APIView):
    def get(self, request, pk):
        tender = _visible(request.user, pk)
        if tender is None or tender.buyer_id != request.user.id:
            return Response({"error": "missing", "message": "Tender not found."}, status=404)
        if not commercial_visible(tender):
            return Response({"error": "sealed", "message": "The statement is available after the deadline."}, status=403)
        binary = comparison_pdf(tender)
        response = HttpResponse(binary, content_type="application/pdf")
        response["Content-Disposition"] = f'attachment; filename="comparison-{tender.code}.pdf"'
        return response


class WorkOrderPdfView(APIView):
    def get(self, request, pk):
        tender = _visible(request.user, pk)
        if tender is None:
            return Response({"error": "missing", "message": "Tender not found."}, status=404)
        order = getattr(tender, "work_order", None)
        if order is None:
            return Response({"error": "missing", "message": "No work order yet."}, status=404)
        binary = work_order_pdf(order)
        response = HttpResponse(binary, content_type="application/pdf")
        response["Content-Disposition"] = f'attachment; filename="{order.reference}.pdf"'
        return response


class CompleteView(APIView):
    def post(self, request, pk):
        tender = _visible(request.user, pk)
        if tender is None:
            return Response({"error": "missing", "message": "Tender not found."}, status=404)
        from marketplace.completion import confirm_completion

        try:
            return Response(confirm_completion(tender, request.user, request.data.get("otp") or ""))
        except DomainError as exc:
            return error_response(exc)


class RateView(APIView):
    def post(self, request, pk):
        tender = _visible(request.user, pk)
        if tender is None:
            return Response({"error": "missing", "message": "Tender not found."}, status=404)
        from marketplace.completion import rate

        try:
            return Response(rate(tender, request.user, request.data.get("stars"), request.data.get("comment") or ""))
        except DomainError as exc:
            return error_response(exc)


class FeaturedBoostView(APIView):
    def post(self, request, pk):
        tender = _owned(request.user, pk)
        if tender is None:
            return Response({"error": "missing", "message": "Tender not found."}, status=404)
        from billing.products import featured_wording, start_featured

        try:
            return Response(start_featured(request.user, tender, bool(request.data.get("accept")), request.data.get("wording") or featured_wording()))
        except DomainError as exc:
            return error_response(exc)


class VerifiedReachView(APIView):
    def post(self, request, pk):
        tender = _owned(request.user, pk)
        if tender is None:
            return Response({"error": "missing", "message": "Tender not found."}, status=404)
        from billing.products import reach_wording, start_verified_reach

        try:
            return Response(start_verified_reach(request.user, tender, bool(request.data.get("accept")), request.data.get("wording") or reach_wording()))
        except DomainError as exc:
            return error_response(exc)


class BidView(APIView):
    def get(self, request):
        if request.user.role != User.Role.VENDOR:
            return Response([])
        rows = []
        for bid in Bid.objects.filter(vendor=request.user).select_related("tender", "vendor"):
            reveal = commercial_visible(bid.tender) or True
            item = bid_payload(bid, reveal=True)
            item["tender_code"] = bid.tender.code
            item["tender_title"] = bid.tender.title
            item["tender_status"] = bid.tender.status
            item["sealed_for_buyer"] = not commercial_visible(bid.tender)
            rows.append(item)
        return Response(rows)

    def post(self, request):
        try:
            bid = place_bid(
                vendor=request.user,
                code=(request.data.get("code") or "").strip(),
                amount=request.data.get("amount_bdt"),
                lead_days=request.data.get("lead_days"),
                channel=Bid.Channel.WEB,
                note=request.data.get("note") or "",
                quantity=request.data.get("quantity") or 1,
                signature=request.data.get("otp") or "",
                joint=bool(request.data.get("joint")),
                partners=request.data.get("partners") or [],
            )
        except DomainError as exc:
            return error_response(exc)
        return Response(bid_payload(bid, reveal=True), status=201)


def _owned(user, pk):
    return Tender.objects.filter(pk=pk, buyer=user).select_related("buyer").first()


def _visible(user, pk):
    tender = Tender.objects.filter(pk=pk).select_related("buyer").first()
    if tender is None:
        return None
    if user.is_staff or tender.buyer_id == user.id:
        return tender
    if tender.invitations.filter(vendor=user).exists() or tender.bids.filter(vendor=user).exists():
        return tender
    return None
