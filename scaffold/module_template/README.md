# {{ app_name }}

Module of the Universal Business Platform.

## Structure (TS v5.1 §6.4)

| Path | Purpose |
|------|---------|
| `manifest.py` | Module manifest: slug, version, dependencies, permissions, events, settings |
| `public.py` | Public interface for other modules: functions and DTOs |
| `events.py` | Events published by this module |
| `handlers.py` | Subscriptions to other modules' events |
| `policies.py` | Object-level access policies |
| `models/` | Models (private) |
| `services/` | Business operations; the only place where state changes (private) |
| `selectors/` | Read queries (private) |
| `api/` | DRF serializers, views, urls |
| `views/`, `templates/` | Dashboard pages (if needed) |
| `tasks.py` | Background tasks |
| `migrations/` | Database migrations |
| `tests/` | Tests |

Other modules may import only `public.py` and `events.py` (TS v5.1 §6.2).
