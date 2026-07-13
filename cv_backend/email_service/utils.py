from django.core.mail import send_mail
from django.conf import settings
from django.template.loader import render_to_string
from email_service.models import EmailConfig

SITE_URL = "https://yampi.eu"

def return_message(user_profile, name, email, message):
    """
    Envía un correo al propietario del perfil con el mensaje del usuario.
    """
    try:
        email_config = EmailConfig.objects.get(user_profile=user_profile)

        remitente = email_config.email_sender
        destinatario = settings.CONTACT_RECIPIENT_EMAIL
        asunto = f"Mensaje de contacto de {name}"

        mensaje = f"""
        De: {name} ({email})
        
        Mensaje:
        {message}

        ---------------------
        Mensaje enviado desde la página web.
        """
        html_message = render_to_string(
            "email_service/contact_notification.html",
            {
                "name": name,
                "email": email,
                "message": message,
                "site_url": SITE_URL,
            },
        )

        send_mail(
            subject=asunto,
            message=mensaje,
            from_email=remitente,
            recipient_list=[destinatario],
            fail_silently=False,
            html_message=html_message,
        )

        return True

    except EmailConfig.DoesNotExist:
        raise Exception("No se ha configurado el email para este usuario.")

def send_back_email(user_profile, name, email, message):
    """
    Envía un correo de respuesta automática al usuario que envió el mensaje.
    """
    try:
        email_config = EmailConfig.objects.get(user_profile=user_profile)

        remitente = email_config.email_sender
        destinatario = email
        asunto = "Gracias por tu mensaje"

        mensaje = f"""
        Hola {name},

        {email_config.default_message}

        ---------------------
        Mensaje enviado automáticamente. No respondas a este correo.
        """
        html_message = render_to_string(
            "email_service/auto_reply.html",
            {
                "name": name,
                "message": message,
                "default_message": email_config.default_message,
                "site_url": SITE_URL,
            },
        )

        send_mail(
            subject=asunto,
            message=mensaje,
            from_email=remitente,
            recipient_list=[destinatario],
            fail_silently=False,
            html_message=html_message,
        )

        return True

    except EmailConfig.DoesNotExist:
        raise Exception("No se ha configurado el email para este usuario.")
