import importlib
import os
import sys
from collections.abc import Iterator
from contextlib import contextmanager
from types import ModuleType
from unittest import mock

from django.conf import settings
from django.core.exceptions import ImproperlyConfigured
from django.test import SimpleTestCase

# Dummy values only; these tests never open a database connection.
VALID_ENV = {
    "DJANGO_SECRET_KEY": "test-only-secret",
    "POSTGRES_DB": "ubp_test",
    "POSTGRES_USER": "ubp",
    "POSTGRES_PASSWORD": "test-only-password",
    "POSTGRES_HOST": "db.invalid",
}

SETTINGS_MODULES = ("config.settings.base", "config.settings.prod")


@contextmanager
def fresh_settings_import(env: dict[str, str]) -> Iterator[None]:
    """Import settings modules from scratch under ``env`` and restore sys.modules afterwards."""
    saved = {name: sys.modules.pop(name) for name in SETTINGS_MODULES if name in sys.modules}
    try:
        with mock.patch.dict(os.environ, env, clear=True):
            yield
    finally:
        for name in SETTINGS_MODULES:
            sys.modules.pop(name, None)
        sys.modules.update(saved)


def import_settings(name: str) -> ModuleType:
    return importlib.import_module(name)


class ActiveSettingsTests(SimpleTestCase):
    def test_database_is_postgresql(self) -> None:
        self.assertEqual(settings.DATABASES["default"]["ENGINE"], "django.db.backends.postgresql")

    def test_time_settings(self) -> None:
        self.assertTrue(settings.USE_TZ)
        self.assertEqual(settings.TIME_ZONE, "UTC")

    def test_contrib_apps_not_installed(self) -> None:
        for app in (
            "django.contrib.auth",
            "django.contrib.admin",
            "django.contrib.sessions",
            "django.contrib.contenttypes",
        ):
            with self.subTest(app=app):
                self.assertNotIn(app, settings.INSTALLED_APPS)

    def test_ops_app_installed(self) -> None:
        self.assertIn("ubp.platform.ops", settings.INSTALLED_APPS)


class BaseSettingsEnvTests(SimpleTestCase):
    def test_loads_with_required_variables(self) -> None:
        with fresh_settings_import(VALID_ENV):
            base = import_settings("config.settings.base")
        self.assertEqual(base.DATABASES["default"]["NAME"], "ubp_test")
        self.assertEqual(base.DATABASES["default"]["PORT"], "5432")
        self.assertFalse(base.DEBUG)

    def test_each_required_variable_is_enforced(self) -> None:
        for name in VALID_ENV:
            env = {key: value for key, value in VALID_ENV.items() if key != name}
            with self.subTest(missing=name), fresh_settings_import(env):
                with self.assertRaisesMessage(ImproperlyConfigured, name):
                    import_settings("config.settings.base")


class ProdSettingsTests(SimpleTestCase):
    def test_debug_off_and_hosts_from_env(self) -> None:
        env = {**VALID_ENV, "DJANGO_ALLOWED_HOSTS": "app.example", "DJANGO_DEBUG": "true"}
        with fresh_settings_import(env):
            prod = import_settings("config.settings.prod")
        self.assertFalse(prod.DEBUG)
        self.assertEqual(prod.ALLOWED_HOSTS, ["app.example"])

    def test_allowed_hosts_required(self) -> None:
        with fresh_settings_import(VALID_ENV):
            with self.assertRaisesMessage(ImproperlyConfigured, "DJANGO_ALLOWED_HOSTS"):
                import_settings("config.settings.prod")
