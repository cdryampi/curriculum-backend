from django.test import TestCase
from django.db import connection
from django.test.utils import CaptureQueriesContext
from django.contrib.auth import get_user_model
from rest_framework.authtoken.models import Token
from .models import UserProfile, Keywords
from education_and_skills.models import Education, Skill, Course
from redes_sociales.models import SocialMediaProfile

User = get_user_model()

class UserTokenTest(TestCase):

    def test_token_is_created_for_new_user(self):
        """
        Verifica que al crear un usuario, se genere automáticamente un token de autenticación.
        """
        user = User.objects.create_user(username="testuser", password="testpassword")

        token = Token.objects.get(user=user) # recuperar el token del usuario, en teoría debería existir porque el signal lo crea automáticamente.

        self.assertIsNotNone(token)
        print(f"✔ Token generado correctamente: {token.key}")

    def test_profile_is_created_for_new_user(self):
        """
        Verifica que al crear un usuario, su perfil también se cree automáticamente.
        """
        user = User.objects.create_user(username="testuser2", password="testpassword")
        profile = UserProfile.objects.get(user=user)

        self.assertIsNotNone(profile)
        print(f"✔ Perfil generado correctamente para {user.username}")

    def test_user_can_authenticate_with_token(self):
        """
        Verifica que el usuario pueda autenticarse correctamente con su token.
        """
        user = User.objects.create_user(username="testuser3", password="testpassword")
        token = Token.objects.get(user=user)

        response = self.client.get("/base/userprofile/private/", HTTP_AUTHORIZATION=f"Token {token.key}")

        self.assertEqual(response.status_code, 200)
        print(f"✔ Autenticación con token exitosa para {user.username}")


class PublicProfileQueriesTest(TestCase):
    """
    Guard contra regresiones N+1 en el perfil público: el endpoint debe
    resolver el perfil y sus relaciones en un número acotado de consultas.
    """

    def setUp(self):
        self.user = User.objects.create_user(username="yampi", password="test-password")
        self.profile = self.user.profile
        self.profile.nombre = "Yampi"
        self.profile.apellido = "Dev"
        self.profile.profesion = "programador_web"
        self.profile.save()

        for i in range(6):
            Education.objects.create(
                user_profile=self.profile,
                title=f"Educación {i}",
                institution="Universidad",
                start_year=2020,
                description="<p>Descripción</p>",
            )
            Skill.objects.create(
                user_profile=self.profile,
                title=f"Skill {i}",
                category="frontend",
                proficiency=80,
            )
            Course.objects.create(
                user_profile=self.profile,
                title=f"Curso {i}",
                platform="Udemy",
                completion_year=2024,
            )
            Keywords.objects.create(user_profile=self.profile, keyword=f"keyword-{i}")
            SocialMediaProfile.objects.create(
                user=self.profile,
                social_media="github",
                profile_link="https://github.com/cdryampi",
            )

    def test_private_profile_does_not_cause_n_plus_one(self):
        # Sin prefetch_related este endpoint dispara una consulta por relación
        # anidada; el bound detecta regresiones N+1.
        with CaptureQueriesContext(connection) as ctx:
            response = self.client.get("/base/userprofile/private/")
        self.assertEqual(response.status_code, 200)
        self.assertIn("education", response.json())
        self.assertLessEqual(
            len(ctx.captured_queries),
            10,
            f"Demasiadas queries en el perfil público: {len(ctx.captured_queries)}",
        )

