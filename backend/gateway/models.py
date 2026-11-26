from django.db import models


class InboundEvent(models.Model):
    dedupe_key = models.CharField(max_length=160, unique=True)
    kind = models.CharField(max_length=32)
    payload = models.JSONField()
    status = models.CharField(max_length=16, default="queued")
    created_at = models.DateTimeField(auto_now_add=True)


class SmsMessage(models.Model):
    direction = models.CharField(max_length=4)  # mt or mo
    msisdn = models.CharField(max_length=32)
    body = models.TextField(blank=True)
    encoding_label = models.CharField(max_length=8, blank=True)  # gsm7 or ucs2
    characters = models.PositiveIntegerField(default=0)
    parts = models.PositiveIntegerField(default=1)
    applink_encoding = models.CharField(max_length=8, blank=True)
    status_code = models.CharField(max_length=16, blank=True)
    status_detail = models.CharField(max_length=160, blank=True)
    request_id = models.CharField(max_length=64, blank=True)
    delivery_status = models.CharField(max_length=32, blank=True)
    tender_code = models.CharField(max_length=16, blank=True)
    channel = models.CharField(max_length=16, default="applink")
    live = models.BooleanField(default=True)
    route_note = models.CharField(max_length=80, blank=True)
    scheduled_for = models.DateTimeField(null=True, blank=True)
    demo_key = models.CharField(max_length=64, blank=True, null=True, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]


class UssdSession(models.Model):
    session_id = models.CharField(max_length=64, unique=True)
    source_address = models.CharField(max_length=64)
    node = models.CharField(max_length=24, default="home")
    payload = models.JSONField(default=dict)
    expires_at = models.DateTimeField()
    updated_at = models.DateTimeField(auto_now=True)


class UssdScreen(models.Model):
    session_id = models.CharField(max_length=64)
    operation = models.CharField(max_length=16)
    message = models.TextField()
    status_code = models.CharField(max_length=16, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["id"]
