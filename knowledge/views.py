from rest_framework import permissions, viewsets
from .models import KnowledgeBase
from .serializers import KnowledgeBaseSerializer


class KnowledgeBaseViewSet(viewsets.ReadOnlyModelViewSet):
    """Read-only API endpoint for subjects, topics, concepts, and prerequisites."""

    queryset = KnowledgeBase.objects.select_related("prerequisite").all()
    serializer_class = KnowledgeBaseSerializer
    permission_classes = [permissions.IsAuthenticated]
