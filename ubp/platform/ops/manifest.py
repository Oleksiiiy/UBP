"""Module manifest (TS v5.1 §6.4).

Contains only the fields required by TS v5.1 §6.4. The full manifest
(TS v5.1 §15.1) and the typed ModuleManifest / Module Registry are introduced
in Phase 2; until then this is plain data and is not loaded by any registry.
"""

MANIFEST: dict[str, object] = {
    "slug": "ops",
    "version": "0.1.0",
    "dependencies": [],
    "permissions": [],
    "events": [],
    "settings": {},
}
