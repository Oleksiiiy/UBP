from django.test import SimpleTestCase
from django.urls import reverse


class HealthEndpointTests(SimpleTestCase):
    """SimpleTestCase forbids database queries, so the endpoint must not touch the DB."""

    def test_route_is_healthz(self) -> None:
        self.assertEqual(reverse("ops:healthz"), "/healthz")

    def test_get_returns_ok(self) -> None:
        response = self.client.get("/healthz")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "application/json")
        self.assertEqual(response.json(), {"status": "ok"})

    def test_post_is_not_allowed(self) -> None:
        response = self.client.post("/healthz", data={}, content_type="application/json")

        self.assertEqual(response.status_code, 405)
