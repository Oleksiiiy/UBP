# Universal Business Platform (UBP)

Universal modular multi-tenant SaaS platform for business management,
websites, automation and industry-specific capabilities.

## Project status

Phase 1 — Foundation.

## Technical baseline

See `docs/adr/0001-baseline-specification.md`.

## Project structure

```
config/         Django project: settings (base/dev/test/prod), urls, wsgi, asgi
ubp/platform/   Platform Kernel
ubp/core/       Business Core
ubp/modules/    Capability Modules
ubp/industries/ Industry Modules
scaffold/       Module template (see scaffold/README.md)
docs/           Specification, Phase 0 architecture, Phase 1 plan, decision log, ADR
```

## Local development

Requirements: Python 3.12, PostgreSQL (UBP's own database).

Configuration is read only from environment variables; see `.env.example`
for the full list. `DJANGO_SETTINGS_MODULE` must always be set explicitly.

```
python -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt   # Windows
# set the variables from .env.example in your shell, then:
python manage.py check
python manage.py test
```

Health endpoint: `GET /healthz` returns `{"status": "ok"}`.