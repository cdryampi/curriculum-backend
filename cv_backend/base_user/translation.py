from modeltranslation.translator import TranslationOptions, register

from .models import Keywords, Meta, UserProfile


@register(UserProfile)
class UserProfileTranslationOptions(TranslationOptions):
    fields = ('resumen_habilidades', 'description')


@register(Keywords)
class KeywordsTranslationOptions(TranslationOptions):
    fields = ('keyword',)


@register(Meta)
class MetaTranslationOptions(TranslationOptions):
    fields = ('meta_title', 'meta_description')
