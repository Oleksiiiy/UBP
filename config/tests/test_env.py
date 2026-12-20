import os
from unittest import mock

from django.core.exceptions import ImproperlyConfigured
from django.test import SimpleTestCase

from config.env import env_bool, env_list, env_required, env_str, require_settings_module


class EnvRequiredTests(SimpleTestCase):
    def test_returns_value(self) -> None:
        with mock.patch.dict(os.environ, {"UBP_TEST_VAR": "value"}):
            self.assertEqual(env_required("UBP_TEST_VAR"), "value")

    def test_missing_raises_with_variable_name(self) -> None:
        with mock.patch.dict(os.environ, {}, clear=True):
            with self.assertRaisesMessage(ImproperlyConfigured, "UBP_TEST_VAR"):
                env_required("UBP_TEST_VAR")

    def test_blank_counts_as_missing(self) -> None:
        with mock.patch.dict(os.environ, {"UBP_TEST_VAR": "   "}):
            with self.assertRaises(ImproperlyConfigured):
                env_required("UBP_TEST_VAR")

    def test_settings_module_is_required(self) -> None:
        with mock.patch.dict(os.environ, {}, clear=True):
            with self.assertRaisesMessage(ImproperlyConfigured, "DJANGO_SETTINGS_MODULE"):
                require_settings_module()


class EnvOptionalTests(SimpleTestCase):
    def test_str_default(self) -> None:
        with mock.patch.dict(os.environ, {}, clear=True):
            self.assertEqual(env_str("UBP_TEST_VAR", "5432"), "5432")

    def test_bool_values(self) -> None:
        for raw, expected in [("1", True), ("true", True), ("Yes", True), ("on", True),
                              ("0", False), ("false", False), ("NO", False), ("off", False)]:
            with self.subTest(raw=raw), mock.patch.dict(os.environ, {"UBP_TEST_VAR": raw}):
                self.assertIs(env_bool("UBP_TEST_VAR", default=not expected), expected)

    def test_bool_default_and_invalid(self) -> None:
        with mock.patch.dict(os.environ, {}, clear=True):
            self.assertFalse(env_bool("UBP_TEST_VAR", default=False))
        with mock.patch.dict(os.environ, {"UBP_TEST_VAR": "maybe"}):
            with self.assertRaises(ImproperlyConfigured):
                env_bool("UBP_TEST_VAR", default=False)

    def test_list_parsing(self) -> None:
        with mock.patch.dict(os.environ, {"UBP_TEST_VAR": " a.example , b.example ,, "}):
            self.assertEqual(env_list("UBP_TEST_VAR"), ["a.example", "b.example"])
        with mock.patch.dict(os.environ, {}, clear=True):
            self.assertEqual(env_list("UBP_TEST_VAR", default=["localhost"]), ["localhost"])
