# Changelog

All notable project changes are documented here.

## [Unreleased]

### Added
- F2 Django Foundation: Django 5.2 project with Django REST Framework.
- Environment-only configuration (`os.environ`), settings for dev, test and prod.
- PostgreSQL as the only database (psycopg 3.3.9).
- Architecture layer packages: Platform Kernel, Business Core, Capability, Industry.
- Module template with `manifest.py`, `public.py` and `events.py`.
- `ops` module with the `/healthz` liveness endpoint.
- Minimal tests for the health endpoint and settings (Django test runner).

### Changed
- `requirements.txt` re-encoded as UTF-8 without BOM; all versions pinned.

## [0.1.0] - 2026-12-01

### Added
- Initial project repository.
- Project documentation structure.