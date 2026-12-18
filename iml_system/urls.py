"""Root URL configuration for iml_system."""
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("django-admin/", admin.site.urls),
    path("accounts/", include("accounts.urls")),
    path("knowledge/", include("knowledge.urls")),
    path("learner-model/", include("learner_model.urls")),
    path("content/", include("content_engine.urls")),
    path("assessment/", include("assessment.urls")),
    path("", include("dashboard.urls")),
]
