from django.contrib import admin
from .models import LearnerModel


@admin.register(LearnerModel)
class LearnerModelAdmin(admin.ModelAdmin):
    list_display = (
        "model_id",
        "learner",
        "concept",
        "proficiency",
        "learner_state",
        "prerequisite_status",
        "knowledge_gap",
        "attempts_count",
        "updated_at",
    )
    list_filter = ("learner_state", "prerequisite_status", "knowledge_gap", "concept__subject")
    search_fields = ("learner__name", "concept__concept", "misconception")
