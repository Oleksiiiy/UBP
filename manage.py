#!/usr/bin/env python
"""Django command-line utility for UBP.

DJANGO_SETTINGS_MODULE must be set explicitly; there is no default (D-008).
"""

import os
import sys


def main() -> None:
    if not os.environ.get("DJANGO_SETTINGS_MODULE", "").strip():
        sys.stderr.write(
            "DJANGO_SETTINGS_MODULE is not set. "
            "Set it explicitly, e.g. DJANGO_SETTINGS_MODULE=config.settings.dev\n"
        )
        sys.exit(1)

    from django.core.management import execute_from_command_line

    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()
