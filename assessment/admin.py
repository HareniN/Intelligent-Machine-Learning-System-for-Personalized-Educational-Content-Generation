from django.contrib import admin
from .models import Assessment, Question


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ("question_id", "concept", "difficulty", "question_type", "correct_answer")
    list_filter = ("difficulty", "question_type", "concept__subject", "concept__topic")
    search_fields = ("text", "concept__concept", "correct_answer")


@admin.register(Assessment)
class AssessmentAdmin(admin.ModelAdmin):
    list_display = (
        "assessment_id",
        "learner",
        "topic",
        "is_correct",
        "score",
        "time_taken",
        "attempts",
        "detected_misconception",
        "created_at",
    )
    list_filter = ("is_correct", "detected_misconception", "topic")
    search_fields = ("learner__name", "topic", "response")
