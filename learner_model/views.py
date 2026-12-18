from rest_framework import permissions, viewsets
from accounts.models import User
from .models import LearnerModel
from .serializers import LearnerModelSerializer


class LearnerModelViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint returning LearnerModel mastery and gap states."""

    serializer_class = LearnerModelSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        qs = LearnerModel.objects.select_related("learner", "concept").all()
        user = self.request.user
        if user.role == User.ROLE_LEARNER and hasattr(user, "learner_profile"):
            return qs.filter(learner=user.learner_profile)
        return qs
