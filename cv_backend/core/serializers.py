from rest_framework import serializers
from .models import Tag

TRANSLATED_FIELD_SUFFIXES = ('_es', '_en', '_qu')


class HideTranslatedFieldsMixin:
    def get_fields(self):
        fields = super().get_fields()
        for field_name in list(fields):
            if field_name.endswith(TRANSLATED_FIELD_SUFFIXES):
                fields.pop(field_name)
        return fields


class TagSerializer(HideTranslatedFieldsMixin, serializers.ModelSerializer):

    class Meta:
        model = Tag
        fields = '__all__'
