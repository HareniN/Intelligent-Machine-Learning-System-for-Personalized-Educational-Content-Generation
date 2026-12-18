
from django.contrib import admin
from .models import KnowledgeBase


@admin.register(KnowledgeBase)
class KnowledgeBaseAdmin(admin.ModelAdmin):
    list_display = (
        "knowledge_id",
        "subject",
        "topic",
        "concept",
        "prerequisite",
    )
    list_filter = (
        "subject",
        "topic",
    )
    search_fields = (
        "subject",
        "topic",
        "concept",
        "learning_objective",
    )
    ordering = ("subject", "topic", "knowledge_id")
