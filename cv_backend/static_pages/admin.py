from django.contrib import admin
from modeltranslation.admin import TranslationAdmin
from .models import StaticPage

@admin.register(StaticPage)
class StaticPageAdmin(TranslationAdmin):
    list_display = ('title', 'slug', 'publicado', 'user_profile')
    search_fields = ('title', 'content')
    list_filter = ('publicado',)
