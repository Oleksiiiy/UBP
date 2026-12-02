"""Public interface of the ops module (TS v5.1 §6.2).

The only module, together with ``events.py``, that other modules may import.
Exposes functions and DTOs only; models, services and selectors stay private.
The interface is versioned in ``manifest.py`` (SemVer, TS v5.1 §14.2).
"""

__all__: list[str] = []
