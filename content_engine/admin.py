from django.contrib import admin
from .models import LearningContent


@admin.register(LearningContent)
class LearningContentAdmin(admin.ModelAdmin):
    list_display = (
        "content_id",
        "topic",
        "concept",
        "content_type",
        "difficulty_level",
        "status",
        "is_valid",
        "generation_mode",
        "generated_at",
    )
    list_filter = ("status", "content_type", "difficulty_level", "is_valid", "generation_mode")
    search_fields = ("topic", "concept__concept", "explanation", "teacher_feedback")
