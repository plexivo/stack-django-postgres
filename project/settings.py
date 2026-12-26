import hashlib
import os
import secrets
import tempfile
from pathlib import Path

import dj_database_url

BASE_DIR = Path(__file__).resolve().parent.parent

# Set SECRET_KEY in Plexivo Secrets for your own. Until then it is made from the
# database's secret address, so it stays the same when the app starts again.
SECRET_KEY = os.environ.get("SECRET_KEY") or hashlib.sha256(("secret-key:" + (os.environ.get("DATABASE_URL") or secrets.token_urlsafe(50))).encode()).hexdigest()
DEBUG = os.environ.get("DEBUG") == "1"
# Plexivo only sends requests for this app's own addresses.
ALLOWED_HOSTS = ["*"]
CSRF_TRUSTED_ORIGINS = [o for o in os.environ.get("CSRF_TRUSTED_ORIGINS", "https://*.plexivo.app").split(",") if o]
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")

INSTALLED_APPS = ["django.contrib.contenttypes", "django.contrib.auth", "tasks"]
MIDDLEWARE = ["django.middleware.security.SecurityMiddleware", "django.middleware.common.CommonMiddleware", "django.middleware.csrf.CsrfViewMiddleware", "django.middleware.clickjacking.XFrameOptionsMiddleware"]
ROOT_URLCONF = "project.urls"
WSGI_APPLICATION = "project.wsgi.application"
TEMPLATES = [{"BACKEND": "django.template.backends.django.DjangoTemplates", "APP_DIRS": True, "OPTIONS": {"context_processors": ["django.template.context_processors.request"]}}]

# Plexivo gives the connection string and the database's own certificate.
DATABASES = {"default": dj_database_url.config(default="postgresql://localhost/app", conn_max_age=60, conn_health_checks=True)}
if os.environ.get("DATABASE_CA_CERT"):
    with tempfile.NamedTemporaryFile("w", suffix=".pem", delete=False) as _ca:
        _ca.write(os.environ["DATABASE_CA_CERT"])
    DATABASES["default"].setdefault("OPTIONS", {})["sslrootcert"] = _ca.name
DATABASES["default"].setdefault("OPTIONS", {})["connect_timeout"] = 8

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
USE_TZ = True
LOGGING = {"version": 1, "handlers": {"console": {"class": "logging.StreamHandler"}}, "root": {"handlers": ["console"], "level": "INFO"}}
