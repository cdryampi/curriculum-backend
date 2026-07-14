from modeltranslation.translator import TranslationOptions, register

from .models import ExperienciaLaboral


@register(ExperienciaLaboral)
class ExperienciaLaboralTranslationOptions(TranslationOptions):
    fields = ('empresa', 'posicion', 'descripcion', 'ubicacion')
