from django.contrib.auth import get_user_model
from django.core import mail
from django.test import TestCase, override_settings

from email_service.models import EmailConfig
from email_service.utils import return_message


@override_settings(EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend")
class ContactEmailTests(TestCase):
    def test_return_message_uses_public_profile_email_as_owner_recipient(self):
        user = get_user_model().objects.create_user(
            username="yampi",
            email="yampi@example.com",
            password="test-password",
        )
        profile = user.profile
        profile.correo_electronico = "cdryampi@gmail.com"
        profile.save()
        EmailConfig.objects.update_or_create(
            user_profile=profile,
            defaults={"email_sender": "cdryampi@gmail.com"},
        )

        return_message(profile, "QA Frontend", "test@yampi.eu", "Mensaje de prueba")

        self.assertEqual(mail.outbox[0].to, ["cdryampi@gmail.com"])
        self.assertIn("QA Frontend", mail.outbox[0].body)
        self.assertIn("test@yampi.eu", mail.outbox[0].body)
