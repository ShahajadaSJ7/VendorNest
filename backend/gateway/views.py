import uuid

from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from accounts.phones import PhoneError, canonical_msisdn, to_tel

from .callbacks import ACK, accept, ingest
from .models import SmsMessage, UssdScreen


def _ack(request, kind):
    return JsonResponse(accept(request, kind))


@csrf_exempt
def ussd_receive(request):
    if request.method != "POST":
        return JsonResponse(ACK)
    return _ack(request, "ussd")


@csrf_exempt
def sms_receive(request):
    if request.method != "POST":
        return JsonResponse(ACK)
    return _ack(request, "sms-mo")


@csrf_exempt
def sms_report(request):
    if request.method != "POST":
        return JsonResponse(ACK)
    return _ack(request, "sms-dlr")


@csrf_exempt
def subscription_notify(request):
    if request.method != "POST":
        return JsonResponse(ACK)
    return _ack(request, "subscription")


@csrf_exempt
def charging_notification(request):
    if request.method != "POST":
        return JsonResponse(ACK)
    return _ack(request, "charging")


class SimulatorMetaView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        if settings.APPLINK_MODE == "live":
            return Response({"enabled": False})
        return Response(
            {
                "enabled": True,
                "mode": settings.APPLINK_MODE,
                "ussd_code": settings.APPLINK_USSD_CODE,
                "shortcode": settings.APPLINK_SMS_SHORTCODE,
                "keyword": settings.APPLINK_SMS_KEYWORD,
                "note": "This handset posts to the same callbacks Applink uses. Charging never runs inside a USSD session.",
            }
        )


class SimulatorSmsView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        """Handset MO. Same ingest path as POST /api/applink/sms/receive/."""
        if settings.APPLINK_MODE == "live":
            return Response({"error": "off", "message": "The simulator is off in live mode."}, status=404)
        try:
            phone = canonical_msisdn(request.data.get("phone") or "")
        except PhoneError as exc:
            return Response({"error": "phone", "message": str(exc)}, status=400)
        message = " ".join(str(request.data.get("message") or "").split())
        if not message:
            return Response({"error": "message", "message": "Type a message, for example vnest."}, status=400)
        request_id = uuid.uuid4().hex
        payload = {
            "version": "1.0",
            "applicationId": settings.APPLINK_APP_ID,
            "sourceAddress": to_tel(phone),
            "message": message,
            "requestId": request_id,
            "encoding": "0",
        }
        ack = ingest("sms-mo", payload, sync=True)
        reply = (
            SmsMessage.objects.filter(direction="mt", msisdn__in=[phone, to_tel(phone)])
            .order_by("-id")
            .values_list("body", flat=True)
            .first()
            or ""
        )
        return Response({"ack": ack, "request_id": request_id, "reply": reply})

    def get(self, request):
        if settings.APPLINK_MODE == "live":
            return Response({"error": "off", "message": "The simulator is off in live mode."}, status=404)
        rows = []
        for sms in SmsMessage.objects.all()[:40]:
            rows.append(
                {
                    "id": sms.id,
                    "direction": sms.direction,
                    "msisdn": sms.msisdn,
                    "body": sms.body,
                    "encoding": sms.encoding_label,
                    "parts": sms.parts,
                    "characters": sms.characters,
                    "status_code": sms.status_code,
                    "delivery_status": sms.delivery_status,
                    "tender_code": sms.tender_code,
                    "created_at": sms.created_at.isoformat(),
                }
            )
        return Response(rows)


class SimulatorUssdView(APIView):
    """Dev handset. Runs the same menu as the callback, and returns the screen
    the separate /ussd/send call would have pushed. Live mode disables it.
    """

    permission_classes = [IsAuthenticated]

    def post(self, request):
        if settings.APPLINK_MODE == "live":
            return Response({"error": "off", "message": "The simulator is off in live mode."}, status=404)
        try:
            phone = canonical_msisdn(request.data.get("phone") or "")
        except PhoneError as exc:
            return Response({"error": "phone", "message": str(exc)}, status=400)
        session_id = str(request.data.get("session_id") or uuid.uuid4().hex)
        operation = request.data.get("operation") or "mo-cont"
        if operation not in ("mo-init", "mo-cont"):
            operation = "mo-cont"
        payload = {
            "version": "1.0",
            "applicationId": settings.APPLINK_APP_ID,
            "message": request.data.get("message") or "",
            "requestId": uuid.uuid4().hex,
            "sessionId": session_id,
            "ussdOperation": operation,
            "sourceAddress": to_tel(phone),
            "encoding": "440",
        }
        ingest("ussd", payload, sync=True)
        screen = UssdScreen.objects.filter(session_id=session_id).order_by("-id").first()
        return Response(
            {
                "ack": ACK,
                "session_id": session_id,
                "screen": screen.message if screen else "",
                "operation": screen.operation if screen else "",
                "status_code": screen.status_code if screen else "",
            }
        )
