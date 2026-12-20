"""WSGI entry point. DJANGO_SETTINGS_MODULE must be set explicitly (D-008)."""

from django.core.wsgi import get_wsgi_application

from config.env import require_settings_module

require_settings_module()

application = get_wsgi_application()
