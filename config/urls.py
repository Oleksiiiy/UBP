"""Root URL configuration."""

from django.urls import include, path

urlpatterns = [
    path("", include("ubp.platform.ops.api.urls")),
]
