from unittest import mock

from django.contrib.auth import get_user_model
from django.core import mail
from django.core.cache import cache
from django.test import TestCase, override_settings
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from rest_framework.throttling import ScopedRateThrottle

from email_service.models import EmailConfig
from email_service.utils import return_message, send_back_email


@override_settings(EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend")
class ContactEmailTests(TestCase):
    @override_settings(CONTACT_RECIPIENT_EMAIL="cdryampi@gmail.com")
    def test_return_message_uses_configured_contact_recipient(self):
        user = get_user_model().objects.create_user(
            username="yampi",
            email="yampi@example.com",
            password="test-password",
        )
        profile = user.profile
        profile.correo_electronico = "otro-destino@example.com"
        profile.save()
        EmailConfig.objects.update_or_create(
            user_profile=profile,
            defaults={"email_sender": "cdryampi@gmail.com"},
        )

        return_message(profile, "QA Frontend", "test@yampi.eu", "Mensaje de prueba")

        self.assertEqual(mail.outbox[0].to, ["cdryampi@gmail.com"])
        self.assertIn("QA Frontend", mail.outbox[0].body)
        self.assertIn("test@yampi.eu", mail.outbox[0].body)
        self.assertEqual(mail.outbox[0].alternatives[0][1], "text/html")
        self.assertIn("Alguien quiere hablar contigo", mail.outbox[0].alternatives[0][0])
        self.assertIn("QA Frontend", mail.outbox[0].alternatives[0][0])

    def test_send_back_email_includes_html_auto_reply(self):
        user = get_user_model().objects.create_user(
            username="yampi",
            email="contacto@yampi.eu",
            password="test-password",
        )
        profile = user.profile
        profile.correo_electronico = "contacto@yampi.eu"
        profile.save()
        EmailConfig.objects.update_or_create(
            user_profile=profile,
            defaults={
                "email_sender": "contacto@yampi.eu",
                "default_message": "Gracias por tu mensaje, te responderé pronto.",
            },
        )

        send_back_email(
            profile,
            "Yampi",
            "yampiersanchezgastelu@gmail.com",
            "Mensaje de prueba",
        )

        self.assertEqual(mail.outbox[0].to, ["yampiersanchezgastelu@gmail.com"])
        self.assertEqual(mail.outbox[0].alternatives[0][1], "text/html")
        self.assertIn("Gracias por escribir, Yampi", mail.outbox[0].alternatives[0][0])
        self.assertIn("Mensaje de prueba", mail.outbox[0].alternatives[0][0])


@override_settings(EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend")
class ContactEndpointTests(APITestCase):
    """Tests del endpoint público de contacto (seguridad y throttling)."""

    def setUp(self):
        cache.clear()
        user = get_user_model().objects.create_user(username="yampi", password="test-password")
        EmailConfig.objects.update_or_create(
            user_profile=user.profile,
            defaults={"email_sender": "cdryampi@gmail.com"},
        )
        self.url = reverse("enviar-correo")
        self.payload = {
            "name": "Yampi",
            "email": "test@example.com",
            "message": "Hola, este es un mensaje de prueba de más de diez caracteres",
        }

    @mock.patch("email_service.views.return_message", return_value=True)
    @mock.patch("email_service.views.send_back_email", return_value=True)
    def test_internal_error_is_not_leaked_to_client(self, *mocks):
        with mock.patch("email_service.views.return_message", side_effect=Exception("Sensitive internal DB detail")):
            response = self.client.post(self.url, self.payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_500_INTERNAL_SERVER_ERROR)
        body = response.content.decode()
        self.assertNotIn("Sensitive internal DB detail", body)
        self.assertIn("No se pudo enviar", body)

    @mock.patch("email_service.views.return_message", return_value=True)
    @mock.patch("email_service.views.send_back_email", return_value=True)
    def test_contact_endpoint_is_rate_limited(self, *mocks):
        with mock.patch.object(ScopedRateThrottle, "THROTTLE_RATES", {"contact": "2/minute"}):
            for _ in range(2):
                response = self.client.post(self.url, self.payload, format="json")
                self.assertEqual(response.status_code, status.HTTP_200_OK, response.content)
            response = self.client.post(self.url, self.payload, format="json")
            self.assertEqual(response.status_code, status.HTTP_429_TOO_MANY_REQUESTS)

    def test_contact_endpoint_validates_payload(self):
        response = self.client.post(self.url, {"name": "", "email": "invalid", "message": ""}, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
