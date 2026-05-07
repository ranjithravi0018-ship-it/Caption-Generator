from rest_framework import serializers
from .models import Caption


class CaptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Caption
        fields = ['id', 'topic', 'style', 'generated_text', 'image', 'image_description', 'is_favorite', 'created_at']
        read_only_fields = ['id', 'created_at', 'image_description']
