from datetime import timedelta

from django.core.cache import cache
from django.test import TestCase, override_settings
from django.utils import timezone

from .models import ContactMessage


def valid_data(**extra):
    date = (timezone.localdate() + timedelta(days=2)).strftime("%d/%m/%Y")
    data = {"last_name": "Dupont", "first_name": "Jean", "phone": "06 12 34 56 78", "email": "jean@exemple.fr",
            "pickup_address": "1 rue A, 06530 Peymeinade", "delivery_address": "2 rue B, 06400 Cannes",
            "delivery_date": date, "prestation": "express"}
    data.update(extra)
    return data


class ContactFormTests(TestCase):
    def setUp(self):
        cache.clear()

    def test_pages_load(self):
        for url in ["/", "/a-propos/", "/services/", "/demandes/contact/", "/mentions-legales/"]:
            self.assertEqual(self.client.get(url).status_code, 200, url)

    def test_valid_submission_is_saved(self):
        r = self.client.post("/demandes/contact/", valid_data())
        self.assertEqual(r.status_code, 302)
        self.assertEqual(ContactMessage.objects.count(), 1)

    def test_required_fields(self):
        r = self.client.post("/demandes/contact/", {})
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, "Ce champ est obligatoire", count=7)

    def test_past_date_and_bad_phone_rejected(self):
        self.assertEqual(self.client.post("/demandes/contact/", valid_data(delivery_date="01/01/2020")).status_code, 200)
        self.assertEqual(self.client.post("/demandes/contact/", valid_data(phone="abc")).status_code, 200)
        self.assertEqual(ContactMessage.objects.count(), 0)

    def test_honeypot_blocks_bots(self):
        self.client.post("/demandes/contact/", valid_data(website="http://spam"))
        self.assertEqual(ContactMessage.objects.count(), 0)

    @override_settings(CONTACT_RATE_LIMIT=2)
    def test_rate_limit(self):
        for _ in range(2):
            self.assertEqual(self.client.post("/demandes/contact/", valid_data()).status_code, 302)
        r = self.client.post("/demandes/contact/", valid_data())
        self.assertEqual(r.status_code, 429)
        self.assertEqual(ContactMessage.objects.count(), 2)

    @override_settings(CONTACT_RATE_LIMIT=1, BEHIND_PROXY=True)
    def test_rate_limit_is_per_ip_behind_proxy(self):
        self.client.post("/demandes/contact/", valid_data(), HTTP_X_FORWARDED_FOR="1.1.1.1")
        r = self.client.post("/demandes/contact/", valid_data(), HTTP_X_FORWARDED_FOR="2.2.2.2")
        self.assertEqual(r.status_code, 302)  # autre IP : autorisée
        r = self.client.post("/demandes/contact/", valid_data(), HTTP_X_FORWARDED_FOR="1.1.1.1")
        self.assertEqual(r.status_code, 429)


class SecurityHeadersTests(TestCase):
    def test_csp_site_is_strict_and_has_no_external_hosts(self):
        r = self.client.get("/")
        csp = r["Content-Security-Policy"]
        self.assertIn("script-src 'self'", csp)
        self.assertNotIn("unsafe-inline", csp)
        self.assertNotIn("http", csp)
        self.assertIn("Permissions-Policy", r)
        self.assertNotIn("cdn.jsdelivr.net", r.content.decode())

    def test_admin_uses_configured_url(self):
        from django.conf import settings
        self.assertEqual(self.client.get("/" + settings.ADMIN_URL).status_code, 302)  # redirige vers le login
