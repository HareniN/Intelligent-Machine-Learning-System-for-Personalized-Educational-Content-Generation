
from rest_framework import serializers
from .models import KnowledgeBase


class KnowledgeBaseSerializer(serializers.ModelSerializer):
    prerequisite_name = serializers.CharField(
        source="prerequisite.concept",
        read_only=True
    )

    class Meta:
        model = KnowledgeBase
        fields = [
            "knowledge_id",
            "subject",
            "topic",
            "concept",
            "prerequisite",
            "prerequisite_name",
            "learning_objective",
        ]
