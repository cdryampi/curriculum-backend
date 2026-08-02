import logging

from rest_framework import generics, status
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.throttling import ScopedRateThrottle
from .utils import return_message, send_back_email
from .serializers import SendEmailSerializer
from core.public_profile import get_public_profile

logger = logging.getLogger(__name__)

class SendEmailView(generics.CreateAPIView):
    """
    Vista para enviar un correo al usuario del perfil autenticado y responder automáticamente.
    """
    serializer_class = SendEmailSerializer
    permission_classes = [AllowAny]
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "contact"

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)  # Valida los datos antes de continuar

        name = serializer.validated_data["name"]
        email = serializer.validated_data["email"]
        message = serializer.validated_data["message"]

        user_profile = get_public_profile()
        if user_profile is None:
            return Response({"error": "Perfil de usuario no encontrado"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            return_message(user_profile, name, email, message)
            send_back_email(user_profile, name, email, message)
            return Response({"mensaje": "Correo enviado con éxito"}, status=status.HTTP_200_OK)
        except Exception:
            # No exponer detalles internos al cliente; loguear para diagnóstico.
            logger.exception("Error enviando correo desde el formulario de contacto")
            return Response(
                {"error": "No se pudo enviar el correo. Inténtalo de nuevo más tarde."},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )
