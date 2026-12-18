from django.urls import path
from .views import GeneratePersonalizedContentAPI, RecommendationsAPI

app_name = "content_engine"

urlpatterns = [
    path("api/generate/<int:knowledge_id>/", GeneratePersonalizedContentAPI.as_view(), name="api_generate"),
    path("api/recommendations/", RecommendationsAPI.as_view(), name="api_recommendations"),
]
