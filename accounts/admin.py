from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import Learner, Teacher, User


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ("email", "username", "full_name", "role", "is_active", "is_staff")
    list_filter = ("role", "is_active", "is_staff")
    search_fields = ("email", "username", "full_name")
    ordering = ("email",)
    fieldsets = BaseUserAdmin.fieldsets + (
        ("Role & Profile", {"fields": ("role", "full_name")}),
    )


@admin.register(Learner)
class LearnerAdmin(admin.ModelAdmin):
    list_display = ("learner_id", "name", "email", "subject", "grade_level", "created_at")
    list_filter = ("subject", "grade_level")
    search_fields = ("name", "email")


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ("teacher_id", "name", "email", "department", "role", "created_at")
    list_filter = ("department", "role")
    search_fields = ("name", "email")
