"""Production settings.

HTTPS, HSTS and reverse-proxy settings are configured with the staging
infrastructure (F9), not in F2.
"""

from django.core.exceptions import ImproperlyConfigured

from config.env import env_list

from .base import *  # noqa: F403

DEBUG = False

ALLOWED_HOSTS = env_list("DJANGO_ALLOWED_HOSTS")
if not ALLOWED_HOSTS:
    raise ImproperlyConfigured("Required environment variable DJANGO_ALLOWED_HOSTS is not set.")

CSRF_COOKIE_SECURE = True
SESSION_COOKIE_SECURE = True
