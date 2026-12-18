from django.urls import path
from . import views

app_name = "dashboard"

urlpatterns = [
    path("", views.home_view, name="home"),
    # Learner
    path("learner/", views.learner_dashboard, name="learner_dashboard"),
    path("learner/subjects/", views.subject_select_view, name="subject_select"),
    path("learner/content/<int:knowledge_id>/", views.personalized_content_view, name="personalized_content"),
    path("learner/progress/", views.progress_report_view, name="progress_report"),
    # Teacher
    path("teacher/", views.teacher_dashboard, name="teacher_dashboard"),
    path("teacher/learner/<int:learner_id>/", views.teacher_learner_detail, name="teacher_learner_detail"),
    path("teacher/analytics/", views.teacher_analytics, name="teacher_analytics"),
    path("teacher/content-review/", views.teacher_content_review, name="teacher_content_review"),
    # Administrator
    path("admin-panel/", views.admin_dashboard, name="admin_dashboard"),
    path("admin-panel/users/", views.admin_users_view, name="admin_users"),
    path("admin-panel/knowledge-base/", views.admin_knowledge_base_view, name="admin_knowledge_base"),
]
