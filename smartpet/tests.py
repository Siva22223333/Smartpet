from django.test import TestCase
from django.urls import reverse

from .models import contactUs


class PublicPageTests(TestCase):
    def test_public_pages_render(self):
        for name in ("dashboard", "service", "contact", "aboutus", "explore", "seemore", "terms", "privacy"):
            with self.subTest(page=name):
                response = self.client.get(reverse(name))
                self.assertEqual(response.status_code, 200)


class ContactApiTests(TestCase):
    def test_contact_submission(self):
        response = self.client.post(
            reverse("addcontactus"),
            {"Name": "Test", "Surname": "User", "Email": "student@example.test", "Message": "Example message"},
            content_type="application/json",
        )
        self.assertEqual(response.status_code, 201)
        self.assertEqual(contactUs.objects.count(), 1)
        self.assertEqual(contactUs.objects.get().Email, "student@example.test")

    def test_oversize_field_is_rejected(self):
        response = self.client.post(
            reverse("addcontactus"),
            {"Name": "x" * 51},
            content_type="application/json",
        )
        self.assertEqual(response.status_code, 400)
        self.assertFalse(contactUs.objects.exists())
