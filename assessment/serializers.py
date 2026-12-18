from rest_framework import serializers
from .models import Assessment, Question


class QuestionSerializer(serializers.ModelSerializer):
    concept_name = serializers.CharField(source="concept.concept", read_only=True)

    class Meta:
        model = Question
        fields = [
            "question_id",
            "concept",
            "concept_name",
            "difficulty",
            "question_type",
            "text",
            "options",
        ]


class AssessmentSerializer(serializers.ModelSerializer):
    question_text = serializers.CharField(source="question.text", read_only=True)

    class Meta:
        model = Assessment
        fields = [
            "assessment_id",
            "learner",
            "topic",
            "question",
            "question_text",
            "response",
            "is_correct",
            "score",
            "time_taken",
            "attempts",
            "detected_misconception",
            "created_at",
        ]
