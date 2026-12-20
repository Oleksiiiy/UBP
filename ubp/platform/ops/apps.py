from django.apps import AppConfig


class OpsConfig(AppConfig):
    # Full dotted path of this package, e.g. "ubp.platform.ops".
    name = __name__.rpartition(".")[0]
    # Explicit app label (D-007). The general label convention is defined by an ADR in Phase 2.
    label = "ops"
