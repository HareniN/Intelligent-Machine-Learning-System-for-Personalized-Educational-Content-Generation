from rest_framework import serializers
from .models import LearnerModel


class LearnerModelSerializer(serializers.ModelSerializer):
    concept_name = serializers.CharField(source="concept.concept", read_only=True)
    topic = serializers.CharField(source="concept.topic", read_only=True)
    subject = serializers.CharField(source="concept.subject", read_only=True)
    accuracy = serializers.FloatField(read_only=True)

    class Meta:
        model = LearnerModel
        fields = [
            "model_id",
            "learner",
            "concept",
            "concept_name",
            "topic",
            "subject",
            "proficiency",
            "learner_state",
            "prerequisite_status",
            "knowledge_gap",
            "misconception",
            "attempts_count",
            "correct_count",
            "accuracy",
            "avg_time_taken",
            "hint_requests",
            "updated_at",
        ]
