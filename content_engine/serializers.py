from rest_framework import serializers
from .models import LearningContent


class LearningContentSerializer(serializers.ModelSerializer):
    concept_name = serializers.CharField(source="concept.concept", read_only=True)

    class Meta:
        model = LearningContent
        fields = [
            "content_id",
            "learner",
            "topic",
            "concept",
            "concept_name",
            "content_type",
            "difficulty_level",
            "explanation",
            "example",
            "practice_questions",
            "summary",
            "remedial_activity",
            "status",
            "teacher_feedback",
            "is_valid",
            "validation_issues",
            "generation_mode",
            "generation_time_ms",
            "generated_at",
        ]
