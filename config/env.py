"""Environment-only configuration helpers.

Configuration is read exclusively from ``os.environ`` (TS v5.1 §44, D-008).
No ``.env`` file is read and no secrets are stored in code. A missing required
variable stops start-up with ``ImproperlyConfigured`` naming the variable.
"""

import os

from django.core.exceptions import ImproperlyConfigured

_TRUE_VALUES = frozenset({"1", "true", "yes", "on"})
_FALSE_VALUES = frozenset({"0", "false", "no", "off"})


def _raw(name: str) -> str | None:
    value = os.environ.get(name)
    if value is None or value.strip() == "":
        return None
    return value.strip()


def env_required(name: str) -> str:
    """Return a required variable or raise ``ImproperlyConfigured``."""
    value = _raw(name)
    if value is None:
        raise ImproperlyConfigured(f"Required environment variable {name} is not set.")
    return value


def env_str(name: str, default: str) -> str:
    """Return an optional string variable."""
    value = _raw(name)
    return default if value is None else value


def env_bool(name: str, default: bool) -> bool:
    """Return an optional boolean variable (1/0, true/false, yes/no, on/off)."""
    value = _raw(name)
    if value is None:
        return default
    lowered = value.lower()
    if lowered in _TRUE_VALUES:
        return True
    if lowered in _FALSE_VALUES:
        return False
    raise ImproperlyConfigured(f"Environment variable {name} must be a boolean, got {value!r}.")


def env_list(name: str, default: list[str] | None = None) -> list[str]:
    """Return an optional comma-separated list variable."""
    value = _raw(name)
    if value is None:
        return list(default or [])
    return [item.strip() for item in value.split(",") if item.strip()]


def require_settings_module() -> str:
    """Ensure ``DJANGO_SETTINGS_MODULE`` is set explicitly (no hidden default, D-008)."""
    return env_required("DJANGO_SETTINGS_MODULE")
