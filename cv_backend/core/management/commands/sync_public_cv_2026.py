"""Replace the configured public profile with verified 2026 CV content."""

from datetime import date
from os import getenv

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.core.files.storage import default_storage

from base_user.models import CustomUser, Meta, UserProfile
from core.models import Tag
from education_and_skills.models import Education, Skill
from experiencia_laboral.models import ExperienciaLaboral
from projects.models import Project
from services.models import Service
from multimedia_manager.models import DocumentFile


PROJECTS = [
    ("Curriculum CMS", "CMS propio para gestionar un CV web, contenido bilingüe, contacto y portfolio.", "https://github.com/cdryampi/curriculum-frontend", ["React", "Django REST", "Tailwind CSS"], 1),
    ("Gaudeix Codex", "Reconstrucción modular de una plataforma de turismo, comercio local y eventos municipales.", "https://github.com/cdryampi/gaudeix-codex", ["Django", "Django REST Framework", "Docker", "CI/CD"], 2),
    ("AI Suite", "Plataforma local-first para flujos de IA, miniapps, trabajos y artefactos.", "https://github.com/cdryampi/ai-suite", ["Python", "Flask", "Astro", "LLM"], 3),
    ("Task Inkor", "Gestor de tareas con asistencia contextual, etiquetado inteligente y experiencia responsive.", "https://github.com/cdryampi/task_inkor", ["Vue 3", "Supabase", "OpenAI"], 4),
    ("Tienda Django", "Ecommerce con autenticación, carrito, pagos, idiomas y pipeline de despliegue.", "https://github.com/cdryampi/tienda-django", ["Django", "Stripe", "PostgreSQL"], 5),
    ("Escandallo", "Monorepo de API REST y SPA con entorno reproducible en Docker y WSL.", "https://github.com/cdryampi/escandallo", ["Laravel", "React", "Docker"], 6),
]

EXPERIENCE = [
    ("Desarrollo continuo", "Proyectos propios y desarrollo full stack", "Mataró, Barcelona", date(2024, 4, 1), None, "Periodo de búsqueda activa y desarrollo continuo. Proyectos propios en CMS, APIs, automatización, IA aplicada y despliegues. No se presenta como empleo contratado."),
    ("Ajuntament de Cabrera de Mar", "Desarrollador full stack", "Cabrera de Mar, Barcelona", date(2023, 3, 1), date(2024, 4, 1), "CMS personalizado para turismo y comercio local, soporte multilingüe y herramienta de gestión de eventos con Python, Django, PostgreSQL y JavaScript."),
    ("Epinium · Maneko · Inqbarna", "Desarrollador full stack y móvil", "Barcelona", date(2021, 11, 1), date(2023, 2, 1), "Mantenimiento y mejora de plataformas web y móviles, prototipos funcionales, WordPress, Kotlin y Jetpack Compose."),
    ("Güell Consulting", "Desarrollador Python", "Mataró, Barcelona", date(2019, 9, 1), date(2021, 10, 1), "Mantenimiento de CRM ecommerce, migraciones de PrestaShop y WooCommerce, pruebas y resolución de incidencias."),
]


class Command(BaseCommand):
    help = "Synchronize the configured public profile with verified 2026 CV information."

    @transaction.atomic
    def handle(self, *args, **options):
        username = getenv("PUBLIC_PROFILE_USERNAME", "yampi")
        user = CustomUser.objects.filter(username=username).first()
        if user is None:
            raise CommandError(f"Public profile user '{username}' does not exist.")

        profile, _ = UserProfile.objects.get_or_create(user=user)
        profile.nombre = "Yanpiere Rafael"
        profile.apellido = "Sánchez Gastelu"
        profile.correo_electronico = "yampiersanchezgastelu@gmail.com"
        profile.resumen_habilidades = "Desarrollador full stack con experiencia en CMS, backoffices, APIs REST, automatización e IA aplicada. Combina Python y Django con React, Vue y TypeScript para crear productos web mantenibles."
        profile.description = "Desarrollador full stack orientado a productos web, herramientas internas y automatización. Allillanchu: una referencia sutil a su identidad andina, con la tecnología útil como centro del trabajo."
        profile.profesion = "programador_web"
        profile.ciudad = "Mataró, Barcelona"
        profile.direccion = None
        profile.edad = None
        profile.telefono = "+34654194788"
        profile.disponibilidad = True
        pdf_name = "documents/CV-YANPIERE-RAFAEL-SANCHEZ-GASTELU-2026.pdf"
        if default_storage.exists(pdf_name):
            document, _ = DocumentFile.objects.get_or_create(
                file=pdf_name,
                defaults={"title": "CV Yanpiere Rafael Sánchez Gastelu 2026"},
            )
            profile.resume_file = document
        profile.save()

        Meta.objects.update_or_create(
            user_profile=profile,
            defaults={
                "meta_title": "Yanpiere Sánchez | Desarrollador Full Stack",
                "meta_description": "Desarrollador full stack especializado en CMS, APIs, productos web y automatización.",
                "meta_color": "#2457E6",
            },
        )

        Project.objects.filter(user_profile=profile).delete()
        Service.objects.filter(user_profile=profile).delete()
        ExperienciaLaboral.objects.filter(user_profile=profile).delete()
        Education.objects.filter(user_profile=profile).delete()
        Skill.objects.filter(user_profile=profile).delete()

        for title, description, link, tag_names, order in PROJECTS:
            project = Project.objects.create(user_profile=profile, title=title, description=description, link=link, start_date=date(2024, 4, 1), order=order)
            tags = [Tag.objects.get_or_create(nombre=name, defaults={"color": "#2457E6"})[0] for name in tag_names]
            project.tags.set(tags)

        for company, role, location, started, ended, description in EXPERIENCE:
            ExperienciaLaboral.objects.create(user_profile=profile, empresa=company, posicion=role, ubicacion=location, fecha_inicio=started, fecha_fin=ended, descripcion=description, publicado=True)

        for title, description in [
            ("Producto y backoffice", "CMS, paneles internos y herramientas que reducen trabajo manual."),
            ("APIs e integraciones", "Servicios Django/REST y conexiones fiables entre datos, negocio y frontend."),
            ("Frontend moderno", "Interfaces React, Vue o TypeScript accesibles, rápidas y pensadas para uso real."),
        ]:
            Service.objects.create(user_profile=profile, title=title, description=description, color="#2457E6", active=True)

        for title, institution, start_year, end_year in [
            ("Técnico Superior en Desarrollo de Aplicaciones Web", "Institut Thos i Codina, Mataró", 2019, 2021),
            ("Técnico en Administración de Sistemas Informáticos y Redes", "Mataró", 2017, 2019),
            ("Python Essentials 1", "Python Institute", 2023, 2024),
        ]:
            Education.objects.create(user_profile=profile, title=title, institution=institution, start_year=start_year, end_year=end_year, description="Formación técnica verificada.")

        for title, category, proficiency in [
            ("Python", "backend", 90), ("Django", "backend", 90), ("APIs REST", "backend", 88), ("React", "frontend", 84),
            ("Vue 3", "frontend", 82), ("TypeScript", "frontend", 82), ("PostgreSQL", "backend", 84), ("Docker", "sysadmin", 82),
        ]:
            Skill.objects.create(user_profile=profile, title=title, category=category, proficiency=proficiency)

        self.stdout.write(self.style.SUCCESS("Public CV profile synchronized with verified 2026 content."))
