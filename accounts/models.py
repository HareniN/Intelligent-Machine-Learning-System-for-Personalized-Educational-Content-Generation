from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Custom user model authenticating via email with explicit role assignment."""

    ROLE_LEARNER = "learner"
    ROLE_TEACHER = "teacher"
    ROLE_ADMIN = "admin"
    ROLE_CHOICES = [
        (ROLE_LEARNER, "Learner"),
        (ROLE_TEACHER, "Teacher"),
        (ROLE_ADMIN, "Administrator"),
    ]

    email = models.EmailField(unique=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default=ROLE_LEARNER)
    full_name = models.CharField(max_length=150, blank=True)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username"]

    def __str__(self):
        return f"{self.full_name or self.email} ({self.get_role_display()})"


class Learner(models.Model):
    """Learner profile matching the class diagram (learner_id, name, email, subject, grade_level)."""

    learner_id = models.AutoField(primary_key=True)
    user = models.OneToOneField(
        User, on_delete=models.CASCADE, related_name="learner_profile"
    )
    name = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    subject = models.CharField(max_length=120, default="Python Programming")
    current_topic = models.CharField(max_length=150, blank=True, default="")
    grade_level = models.CharField(max_length=60, default="Undergraduate - Year 2")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["learner_id"]

    def __str__(self):
        return f"{self.name} ({self.subject})"


class Teacher(models.Model):
    """Teacher profile matching the class diagram (teacher_id, name, email, department, role)."""

    teacher_id = models.AutoField(primary_key=True)
    user = models.OneToOneField(
        User, on_delete=models.CASCADE, related_name="teacher_profile"
    )
    name = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    department = models.CharField(max_length=120, default="Computer Science and Engineering")
    role = models.CharField(max_length=100, default="Assistant Professor")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["teacher_id"]

    def __str__(self):
        return f"{self.name} - {self.department}"
