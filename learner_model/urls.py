from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import LearnerModelViewSet

app_name = "learner_model"

router = DefaultRouter()
router.register("states", LearnerModelViewSet, basename="state")

urlpatterns = [
    path("api/", include(router.urls)),
]
