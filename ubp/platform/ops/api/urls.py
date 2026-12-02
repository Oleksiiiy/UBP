"""URL routes of the ops module."""

from django.urls import path

from .views import HealthView

app_name = "ops"

urlpatterns = [
    path("healthz", HealthView.as_view(), name="healthz"),
]
