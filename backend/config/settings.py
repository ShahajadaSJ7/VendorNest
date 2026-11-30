"""VendorNest settings.

Applink credentials are read from the environment only. Nothing in this module
is a live application id or password.
"""

import os
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY", "dev-only-change-on-the-vps")
DEBUG = os.environ.get("DJANGO_DEBUG", "1") == "1"
ALLOWED_HOSTS = [h.strip() for h in os.environ.get("ALLOWED_HOSTS", "*").split(",") if h.strip()]

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "rest_framework",
    "rest_framework.authtoken",
    "corsheaders",
    "accounts",
    "marketplace",
    "gateway",
    "billing",
]

MIDDLEWARE = [
    "corsheaders.middleware.CorsMiddleware",
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "config.urls"
WSGI_APPLICATION = "config.wsgi.application"
AUTH_USER_MODEL = "accounts.User"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    }
]

# pytest is already imported when Django loads under the test runner.
TESTING = "pytest" in sys.modules

if TESTING or os.environ.get("USE_SQLITE") == "1":
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": BASE_DIR / "test.sqlite3",
        }
    }
else:
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.postgresql",
            "NAME": os.environ.get("POSTGRES_DB", "vendornest"),
            "USER": os.environ.get("POSTGRES_USER", "vendornest"),
            "PASSWORD": os.environ.get("POSTGRES_PASSWORD", "vendornest"),
            "HOST": os.environ.get("POSTGRES_HOST", "127.0.0.1"),
            "PORT": os.environ.get("POSTGRES_PORT", "5432"),
        }
    }

LANGUAGE_CODE = "en-us"
TIME_ZONE = "Asia/Dhaka"
USE_I18N = True
USE_TZ = True
STATIC_URL = "static/"
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

CORS_ALLOWED_ORIGINS = [
    "http://localhost:43123",
    "http://127.0.0.1:43123",
]

REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": [
        "rest_framework.authentication.TokenAuthentication",
    ],
    "DEFAULT_PERMISSION_CLASSES": [
        "rest_framework.permissions.IsAuthenticated",
    ],
}

# mock: no network, demo OTP, simulator enabled.
# limited: live calls, but only APPLINK_WHITELIST numbers leave the server.
# live: live calls, no local whitelist (the portal still enforces its own).
APPLINK_MODE = os.environ.get("APPLINK_MODE", "mock")
APPLINK_APP_ID = os.environ.get("APPLINK_APP_ID", "APP_DEMO")
APPLINK_PASSWORD = os.environ.get("APPLINK_PASSWORD", "")
# One URL per provisioned service. Empty means that API is off: the client
# refuses the call instead of guessing a host (which would come back as E1309).
APPLINK_SMS_SEND_URL = os.environ.get("APPLINK_SMS_SEND_URL", "")
APPLINK_USSD_SEND_URL = os.environ.get("APPLINK_USSD_SEND_URL", "")
APPLINK_SUBSCRIPTION_SEND_URL = os.environ.get("APPLINK_SUBSCRIPTION_SEND_URL", "")
APPLINK_SUBSCRIPTION_QUERY_BASE_URL = os.environ.get("APPLINK_SUBSCRIPTION_QUERY_BASE_URL", "")
APPLINK_SUBSCRIPTION_CHARGING_INFO_URL = os.environ.get("APPLINK_SUBSCRIPTION_CHARGING_INFO_URL", "")
APPLINK_OTP_REQUEST_URL = os.environ.get("APPLINK_OTP_REQUEST_URL", "")
APPLINK_OTP_VERIFY_URL = os.environ.get("APPLINK_OTP_VERIFY_URL", "")
APPLINK_CAAS_DEBIT_URL = os.environ.get("APPLINK_CAAS_DEBIT_URL", "")
APPLINK_CAAS_OTP_VERIFY_URL = os.environ.get("APPLINK_CAAS_OTP_VERIFY_URL", "")
APPLINK_CAAS_BALANCE_URL = os.environ.get("APPLINK_CAAS_BALANCE_URL", "")
# Provisioned alias for VendrNest. 21213 is the SMS shortcode. Omit the field
# only when this is empty — an unprovisioned value fails with E1331.
APPLINK_SMS_SOURCE = os.environ.get("APPLINK_SMS_SOURCE", "21213")
APPLINK_SMS_SHORTCODE = os.environ.get("APPLINK_SMS_SHORTCODE", "21213")
APPLINK_SMS_KEYWORD = os.environ.get("APPLINK_SMS_KEYWORD", "vnest")
# Users dial *213*847# (service code 213, keyword 847).
APPLINK_USSD_CODE = os.environ.get("APPLINK_USSD_CODE", "*213*847#")
APPLINK_WHITELIST = [
    p.strip() for p in os.environ.get("APPLINK_WHITELIST", "").split(",") if p.strip()
]
APPLINK_CALLBACK_IPS = os.environ.get("APPLINK_CALLBACK_IPS", "")
# Shown and accepted only when APPLINK_MODE=mock. Live mode never reads this.
DEMO_OTP = os.environ.get("DEMO_OTP", "123456")
# Tests set this so a callback is fully processed before the ack returns.
_eager_default = "1" if "pytest" in sys.modules else "0"
APPLINK_EAGER_JOBS = os.environ.get("APPLINK_EAGER_JOBS", _eager_default) == "1"
USSD_SESSION_TTL_SECONDS = int(os.environ.get("USSD_SESSION_TTL_SECONDS", "120"))
