from django.shortcuts import get_object_or_404
from rest_framework import permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from accounts.models import User
from knowledge.models import KnowledgeBase
from .content_validator import generate_and_save_validated_content
from .recommender import recommend_topics_for_learner
from .serializers import LearningContentSerializer


class GeneratePersonalizedContentAPI(APIView):
    """API endpoint to generate validated personalized content for a concept."""

    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, knowledge_id):
        if request.user.role != User.ROLE_LEARNER or not hasattr(request.user, "learner_profile"):
            return Response(
                {"detail": "Only learners can generate personalized content via this endpoint."},
                status=status.HTTP_403_FORBIDDEN,
            )
        concept = get_object_or_404(KnowledgeBase, pk=knowledge_id)
        hint_requested = bool(request.data.get("hint_requested", False))
        content, validation = generate_and_save_validated_content(
            request.user.learner_profile, concept, hint_requested=hint_requested
        )
        return Response(
            {
                "content": LearningContentSerializer(content).data,
                "validation": validation,
            },
            status=status.HTTP_201_CREATED,
        )


class RecommendationsAPI(APIView):
    """API endpoint returning hybrid content recommendations for the current learner."""

    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        if request.user.role != User.ROLE_LEARNER or not hasattr(request.user, "learner_profile"):
            return Response({"recommendations": []})
        recs = recommend_topics_for_learner(request.user.learner_profile, limit=6)
        payload = [
            {
                "knowledge_id": r["knowledge_id"],
                "subject": r["subject"],
                "topic": r["topic"],
                "concept_name": r["concept_name"],
                "proficiency": r["proficiency"],
                "target_difficulty": r["target_difficulty"],
                "reason": r["reason"],
                "hybrid_score": r["hybrid_score"],
            }
            for r in recs
        ]
        return Response({"recommendations": payload})
