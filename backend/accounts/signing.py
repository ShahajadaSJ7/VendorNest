"""App-side signing codes.

Q1: Applink `/otp/request` activates a subscription, so it is not used to sign
each bid or award. In mock mode the sandbox code is DEMO_OTP and is shown in
the UI. A live deployment would send a fresh code by SMS through the alert layer.
"""

from django.conf import settings

from common import DomainError


def accept_code(code: str, purpose: str) -> str:
    given = str(code or "").strip()
    if settings.APPLINK_MODE == "mock":
        if given != settings.DEMO_OTP:
            raise DomainError("otp", "That signing code was not accepted.")
        return f"sandbox-{purpose}"
    raise DomainError(
        "otp",
        "Live signing codes are not configured. Use mock mode for the demo.",
    )
