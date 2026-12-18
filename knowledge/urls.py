from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import KnowledgeBaseViewSet

app_name = "knowledge"

router = DefaultRouter()
router.register("concepts", KnowledgeBaseViewSet, basename="concept")

urlpatterns = [
    path("api/", include(router.urls)),
]
