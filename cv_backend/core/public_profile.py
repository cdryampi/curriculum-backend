from django.conf import settings

from base_user.models import UserProfile


def get_public_profile():
    username = getattr(settings, "PUBLIC_PROFILE_USERNAME", "").strip()
    # select_related + prefetch_related evitan N+1 al serializar el perfil
    # completo (foto, resume, meta, education, skills, courses, keywords, socials).
    queryset = (
        UserProfile.objects.select_related("user", "foto", "resume_file")
        .prefetch_related(
            "meta",
            "education",
            "education__tags",
            "skills",
            "skills__logo",
            "courses",
            "keywords",
            "social_media_profiles",
        )
        .order_by("id")
    )
    if username:
        return queryset.filter(user__username=username).first()
    return queryset.first()


def public_profile_queryset(model, relation_field="user_profile"):
    profile = get_public_profile()
    if profile is None:
        return model.objects.none()
    return model.objects.filter(**{relation_field: profile})
