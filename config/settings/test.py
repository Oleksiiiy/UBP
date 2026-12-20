"""Test settings.

Uses the same PostgreSQL configuration as other environments; SQLite is not
used (Phase 0 §21, D-008).
"""

from .base import *  # noqa: F403

DEBUG = False
