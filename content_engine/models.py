from django.db import models
from accounts.models import Learner, Teacher
from knowledge.models import KnowledgeBase


class LearningContent(models.Model):
    """Generated educational content matching the class diagram."""

    STATUS_PENDING = "pending"
    STATUS_APPROVED = "approved"
    STATUS_REJECTED = "rejected"
    STATUS_CHOICES = [
        (STATUS_PENDING, "Pending Review"),
        (STATUS_APPROVED, "Approved"),
        (STATUS_REJECTED, "Rejected"),
    ]

    TYPE_CHOICES = [
        ("introduction", "Introduction"),
        ("reinforcement", "Reinforcement"),
        ("remediation", "Remediation"),
        ("advanced_practice", "Advanced Practice"),
        ("assessment_preparation", "Assessment Preparation"),
        ("revision", "Revision"),
    ]

    DIFFICULTY_CHOICES = [
        ("low", "Low"),
        ("medium", "Medium"),
        ("high", "High"),
    ]

    content_id = models.AutoField(primary_key=True)
    learner = models.ForeignKey(
        Learner,
        null=True,
        blank=True,
        on_delete=models.CASCADE,
        related_name="learning_contents",
    )
    topic = models.CharField(max_length=150)
    concept = models.ForeignKey(
        KnowledgeBase, on_delete=models.CASCADE, related_name="learning_contents"
    )
    content_type = models.CharField(max_length=40, choices=TYPE_CHOICES, default="introduction")
    difficulty_level = models.CharField(max_length=20, choices=DIFFICULTY_CHOICES, default="low")
    explanation = models.TextField()
    example = models.TextField()
    practice_questions = models.JSONField(default=list, blank=True)
    summary = models.TextField(blank=True, default="")
    remedial_activity = models.TextField(blank=True, default="")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_APPROVED)
    teacher_feedback = models.TextField(blank=True, default="")
    reviewed_by = models.ForeignKey(
        Teacher,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="reviewed_contents",
    )
    is_valid = models.BooleanField(default=True)
    validation_issues = models.JSONField(default=list, blank=True)
    generation_mode = models.CharField(max_length=40, default="mode_a_template")
    generation_time_ms = models.FloatField(default=0.0)
    generated_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-generated_at"]

    def __str__(self):
        return f"{self.concept.concept} [{self.content_type} | {self.difficulty_level}] ({self.status})"
