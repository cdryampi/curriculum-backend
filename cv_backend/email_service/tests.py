from django.contrib.auth import get_user_model
from django.core import mail
from django.test import TestCase, override_settings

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
