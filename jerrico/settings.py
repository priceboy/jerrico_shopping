import os
from pathlib import Path
from django.core.exceptions import ImproperlyConfigured
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")
load_dotenv(BASE_DIR / ".env.local")
DEBUG_DEFAULT = "false" if os.environ.get("VERCEL") else "true"
DEBUG = os.environ.get("DEBUG", DEBUG_DEFAULT).strip().lower() in {"1", "true", "yes", "on"}
SECRET_KEY = os.environ.get("SECRET_KEY", "django-insecure-local-development-only-change-before-deployment")
if not DEBUG and SECRET_KEY.startswith("django-insecure-local-development-only"):
    raise ImproperlyConfigured("Set SECRET_KEY in the deployment environment.")

ALLOWED_HOSTS = ["localhost", "127.0.0.1"]
ALLOWED_HOSTS.extend(host.strip() for host in os.environ.get("ALLOWED_HOSTS", "").split(",") if host.strip())
for vercel_host_var in ("VERCEL_URL", "VERCEL_PROJECT_PRODUCTION_URL"):
    vercel_host = os.environ.get(vercel_host_var, "").strip()
    if vercel_host:
        ALLOWED_HOSTS.append(vercel_host.removeprefix("https://").removeprefix("http://").split("/")[0])

INSTALLED_APPS = [
    "django.contrib.admin", "django.contrib.auth", "django.contrib.contenttypes",
    "django.contrib.sessions", "django.contrib.messages", "django.contrib.staticfiles",
    "catalogue.apps.CatalogueConfig", "storefront.apps.StorefrontConfig",
]
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.locale.LocaleMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]
ROOT_URLCONF = "jerrico.urls"
TEMPLATES = [{
    "BACKEND": "django.template.backends.django.DjangoTemplates",
    "DIRS": [BASE_DIR / "templates"], "APP_DIRS": True,
    "OPTIONS": {"context_processors": [
        "django.template.context_processors.request", "django.contrib.auth.context_processors.auth",
        "django.contrib.messages.context_processors.messages", "storefront.context_processors.store_settings",
    ]},
}]
WSGI_APPLICATION = "jerrico.wsgi.application"
ASGI_APPLICATION = "jerrico.asgi.application"

DATABASE_URL = os.environ.get("DATABASE_URL", "").strip()
if DATABASE_URL:
    import dj_database_url
    DATABASES = {"default": dj_database_url.parse(DATABASE_URL, conn_max_age=0, ssl_require=True)}
    if ":6543/" in DATABASE_URL:
        DATABASES["default"]["DISABLE_SERVER_SIDE_CURSORS"] = True
else:
    DATABASES = {"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": BASE_DIR / "db.sqlite3"}}

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]
LANGUAGE_CODE = "en"
USE_I18N = True
LANGUAGES = [("en", "English"), ("fr", "Français")]
LOCALE_PATHS = [BASE_DIR / "locale"]
TIME_ZONE = "Africa/Douala"
USE_I18N = True
USE_TZ = True
STATIC_URL = "/static/"
STATICFILES_DIRS = [BASE_DIR / "static"]
STATIC_ROOT = BASE_DIR / "staticfiles"
MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
LOGIN_URL = "login"
LOGIN_REDIRECT_URL = "dashboard"
LOGOUT_REDIRECT_URL = "home"

csrf_origins = [origin.strip().rstrip("/") for origin in os.environ.get("CSRF_TRUSTED_ORIGINS", "").split(",") if origin.strip()]
for vercel_host_var in ("VERCEL_URL", "VERCEL_PROJECT_PRODUCTION_URL"):
    vercel_host = os.environ.get(vercel_host_var, "").strip().removeprefix("https://").removeprefix("http://").split("/")[0]
    if vercel_host:
        csrf_origins.append(f"https://{vercel_host}")
CSRF_TRUSTED_ORIGINS = list(dict.fromkeys(csrf_origins))
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
SESSION_COOKIE_SECURE = not DEBUG
CSRF_COOKIE_SECURE = not DEBUG
SECURE_SSL_REDIRECT = not DEBUG

STORAGE_ENV_KEYS = [
    "SUPABASE_S3_ENDPOINT_URL", "SUPABASE_S3_REGION", "SUPABASE_S3_ACCESS_KEY_ID",
    "SUPABASE_S3_SECRET_ACCESS_KEY", "SUPABASE_STORAGE_BUCKET", "SUPABASE_STORAGE_PUBLIC_URL",
]
storage_values = {key: os.environ.get(key, "").strip() for key in STORAGE_ENV_KEYS}
storage_is_configured = all(storage_values.values())
if any(storage_values.values()) and not storage_is_configured:
    missing = ", ".join(key for key, value in storage_values.items() if not value)
    raise ImproperlyConfigured(f"Complete all Supabase Storage environment variables. Missing: {missing}")
if not DEBUG and not storage_is_configured:
    raise ImproperlyConfigured("Set all SUPABASE_STORAGE_* and SUPABASE_S3_* variables before production deployment so uploads persist.")

if storage_is_configured:
    STORAGES = {
        "default": {
            "BACKEND": "catalogue.storage.SupabasePublicMediaStorage",
            "OPTIONS": {
                "access_key": storage_values["SUPABASE_S3_ACCESS_KEY_ID"],
                "secret_key": storage_values["SUPABASE_S3_SECRET_ACCESS_KEY"],
                "bucket_name": storage_values["SUPABASE_STORAGE_BUCKET"],
                "endpoint_url": storage_values["SUPABASE_S3_ENDPOINT_URL"],
                "region_name": storage_values["SUPABASE_S3_REGION"],
                "addressing_style": "path",
                "signature_version": "s3v4",
                "querystring_auth": False,
                "file_overwrite": False,
                "public_url": storage_values["SUPABASE_STORAGE_PUBLIC_URL"],
            },
        },
        "staticfiles": {"BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage"},
    }
