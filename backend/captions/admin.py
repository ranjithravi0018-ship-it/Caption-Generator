from django.contrib import admin
from .models import Caption


@admin.register(Caption)
class CaptionAdmin(admin.ModelAdmin):
    list_display = ['topic', 'style', 'is_favorite', 'created_at']
    list_filter = ['style', 'is_favorite', 'created_at']
    search_fields = ['topic', 'generated_text']
