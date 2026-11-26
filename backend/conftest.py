import os

os.environ.setdefault("USE_SQLITE", "1")
os.environ.setdefault("APPLINK_EAGER_JOBS", "1")
os.environ.setdefault("APPLINK_MODE", "mock")
os.environ.setdefault("APPLINK_APP_ID", "APP_DEMO")
os.environ.setdefault("DJANGO_SECRET_KEY", "test-secret")
os.environ.setdefault("DJANGO_DEBUG", "0")
