"""Suite de tests de seguridad del backend.

Verifica el hardening aplicado en settings.py y el guard de SECRET_KEY.
"""

import os
import subprocess
import sys

from django.conf import settings
from django.test import SimpleTestCase, TestCase
from django.test.utils import override_settings
from rest_framework.test import APITestCase


class SecuritySettingsTests(SimpleTestCase):
    """Chequeos deterministas sobre la configuración de seguridad."""

    def test_security_middleware_chain_present(self):
        middleware = settings.MIDDLEWARE
        self.assertIn("django.middleware.security.SecurityMiddleware", middleware)
        self.assertIn("django.middleware.gzip.GZipMiddleware", middleware)
        self.assertIn("django.middleware.clickjacking.XFrameOptionsMiddleware", middleware)
        self.assertIn("corsheaders.middleware.CorsMiddleware", middleware)

    def test_clickjacking_protection_enabled(self):
        self.assertEqual(settings.X_FRAME_OPTIONS, "DENY")

    def test_mime_sniffing_disabled(self):
        self.assertTrue(settings.SECURE_CONTENT_TYPE_NOSNIFF)

    def test_referrer_policy_restricted(self):
        self.assertEqual(settings.SECURE_REFERRER_POLICY, "same-origin")

    def test_cookies_hardened(self):
        self.assertTrue(settings.SESSION_COOKIE_HTTPONLY)
        self.assertTrue(settings.CSRF_COOKIE_HTTPONLY)
        self.assertEqual(settings.SESSION_COOKIE_SAMESITE, "Lax")

    def test_proxy_ssl_header_configured(self):
        self.assertEqual(settings.SECURE_PROXY_SSL_HEADER, ("HTTP_X_FORWARDED_PROTO", "https"))

    def test_upload_size_limits_configured(self):
        self.assertGreater(settings.DATA_UPLOAD_MAX_MEMORY_SIZE, 0)
        self.assertGreater(settings.FILE_UPLOAD_MAX_MEMORY_SIZE, 0)
        self.assertEqual(settings.DATA_UPLOAD_MAX_MEMORY_SIZE, settings.FILE_UPLOAD_MAX_MEMORY_SIZE)

    def test_throttle_scopes_registered(self):
        rates = settings.REST_FRAMEWORK.get("DEFAULT_THROTTLE_RATES", {})
        self.assertIn("contact", rates)
        self.assertIn("gpt-actions", rates)

    def test_gpt_actions_app_uses_bearer_authentication(self):
        from gpt_actions.authentication import BearerTokenAuthentication
        self.assertEqual(BearerTokenAuthentication.keyword, "Bearer")


class SecretKeyGuardTests(TestCase):
    """Comprueba que el proyecto no arranca en producción sin SECRET_KEY."""

    def _run_with_env(self, extra_env):
        env = os.environ.copy()
        env.pop("SECRET_KEY", None)
        env.update(extra_env)
        env["DJANGO_SETTINGS_MODULE"] = "cv_backend.settings"
        env["PYTHONPATH"] = str(settings.BASE_DIR)
        return subprocess.run(
            [sys.executable, "-c", "import django; django.setup()"],
            cwd=str(settings.BASE_DIR),
            env=env,
            capture_output=True,
            text=True,
            timeout=60,
        )

    def test_missing_secret_key_raises_in_production(self):
        result = self._run_with_env({"DEBUG": "False"})
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("SECRET_KEY", result.stderr)

    def test_dev_default_secret_key_raises_in_production(self):
        result = self._run_with_env({"DEBUG": "False", "SECRET_KEY": "django-insecure-dev-only"})
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("SECRET_KEY", result.stderr)

    def test_valid_secret_key_allows_start_in_production(self):
        result = self._run_with_env({"DEBUG": "False", "SECRET_KEY": "a-strong-production-secret-key-1234567890"})
        self.assertEqual(result.returncode, 0, result.stderr)


@override_settings(
    CORS_ALLOW_ALL_ORIGINS=False,
    CORS_ALLOWED_ORIGINS=["https://yampi.eu"],
)
class CorsPreflightTests(APITestCase):
    """El CORS debe permitir solo los origenes de la whitelist."""

    def test_preflight_allows_configured_origin(self):
        response = self.client.options(
            "/base/userprofile/private/",
            HTTP_ORIGIN="https://yampi.eu",
            HTTP_ACCESS_CONTROL_REQUEST_METHOD="GET",
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.headers.get("Access-Control-Allow-Origin"), "https://yampi.eu")

    def test_preflight_blocks_unconfigured_origin(self):
        response = self.client.options(
            "/base/userprofile/private/",
            HTTP_ORIGIN="https://evil.example.com",
            HTTP_ACCESS_CONTROL_REQUEST_METHOD="GET",
        )
        self.assertEqual(response.status_code, 200)
        self.assertNotIn("Access-Control-Allow-Origin", response.headers)
