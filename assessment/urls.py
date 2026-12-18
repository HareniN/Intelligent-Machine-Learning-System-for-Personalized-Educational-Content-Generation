from django.urls import path
from . import views

app_name = "assessment"

urlpatterns = [
    path("take/<int:knowledge_id>/", views.assessment_page, name="take"),
    path("api/submit/", views.SubmitAssessmentAPI.as_view(), name="api_submit"),
]
