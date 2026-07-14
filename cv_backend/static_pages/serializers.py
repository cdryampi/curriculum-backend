from rest_framework import serializers
from core.serializers import HideTranslatedFieldsMixin
from .models import StaticPage
from multimedia_manager.serializers import MediaFileSerializer

class StaticPageSerializer(HideTranslatedFieldsMixin, serializers.ModelSerializer):

    image = MediaFileSerializer(read_only=True)

    class Meta:
        model = StaticPage
        fields = '__all__'
