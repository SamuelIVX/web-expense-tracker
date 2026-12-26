"""Check the anonymous entry point without a production database."""
from django.test import SimpleTestCase
from django.urls import reverse


class HomeTests(SimpleTestCase):
    """Anonymous visitors should reach the login form."""

    def test_anonymous_home_redirects_to_login(self) -> None:
        """Follow the redirect to verify the target is available."""
        self.assertRedirects(self.client.get("/"), reverse("login"))
