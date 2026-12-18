from django.db import models
from accounts.models import Learner
from knowledge.models import KnowledgeBase


class Question(models.Model):
    """Assessment question matching the class diagram (question_id, concept, difficulty, text, options, correct_answer, explanation)."""

    DIFF_LOW = "low"
    DIFF_MEDIUM = "medium"
    DIFF_HIGH = "high"
    DIFFICULTY_CHOICES = [
        (DIFF_LOW, "Low"),
        (DIFF_MEDIUM, "Medium"),
        (DIFF_HIGH, "High"),
    ]

    TYPE_MCQ = "mcq"
    TYPE_SHORT = "short_answer"
    QUESTION_TYPE_CHOICES = [
        (TYPE_MCQ, "Multiple Choice"),
        (TYPE_SHORT, "Short Answer"),
    ]

    question_id = models.AutoField(primary_key=True)
    concept = models.ForeignKey(
        KnowledgeBase, on_delete=models.CASCADE, related_name="questions"
    )
    difficulty = models.CharField(
        max_length=20, choices=DIFFICULTY_CHOICES, default=DIFF_LOW
    )
    question_type = models.CharField(
        max_length=20, choices=QUESTION_TYPE_CHOICES, default=TYPE_MCQ
    )
    text = models.TextField()
    options = models.JSONField(default=list, blank=True)
    correct_answer = models.CharField(max_length=300)
    explanation = models.TextField()
    misconception_hints = models.JSONField(default=dict, blank=True)

    class Meta:
        ordering = ["concept", "difficulty", "question_id"]

    def __str__(self):
        return f"[{self.difficulty.upper()}] {self.concept.concept}: {self.text[:60]}"


class Assessment(models.Model):
    """Learner response record matching the class diagram."""

    assessment_id = models.AutoField(primary_key=True)
    learner = models.ForeignKey(
        Learner, on_delete=models.CASCADE, related_name="assessments"
    )
    topic = models.CharField(max_length=150)
    question = models.ForeignKey(
        Question, on_delete=models.CASCADE, related_name="assessments"
    )
    response = models.TextField()
    is_correct = models.BooleanField(default=False)
    score = models.FloatField(default=0.0)
    time_taken = models.FloatField(default=0.0)
    attempts = models.PositiveIntegerField(default=1)
    detected_misconception = models.CharField(max_length=120, blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        status = "Correct" if self.is_correct else "Incorrect"
        return f"{self.learner.name} | {self.topic} | {status} ({self.score})"
