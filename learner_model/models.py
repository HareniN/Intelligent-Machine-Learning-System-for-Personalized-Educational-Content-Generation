from django.db import models
from accounts.models import Learner
from knowledge.models import KnowledgeBase


class LearnerModel(models.Model):
    """Tracks per-learner, per-concept BKT proficiency, gaps, and misconceptions."""

    STATE_NOT_ATTEMPTED = "not_attempted"
    STATE_MASTERED = "mastered"
    STATE_PARTIAL = "partially_understood"
    STATE_GAP = "knowledge_gap"
    STATE_CHOICES = [
        (STATE_NOT_ATTEMPTED, "Not Attempted"),
        (STATE_MASTERED, "Mastered"),
        (STATE_PARTIAL, "Partially Understood"),
        (STATE_GAP, "Knowledge Gap"),
    ]

    PREREQ_MET = "met"
    PREREQ_WEAK = "weak"
    PREREQ_MISSING = "missing"
    PREREQ_CHOICES = [
        (PREREQ_MET, "Met"),
        (PREREQ_WEAK, "Weak"),
        (PREREQ_MISSING, "Missing"),
    ]

    model_id = models.AutoField(primary_key=True)
    learner = models.ForeignKey(
        Learner, on_delete=models.CASCADE, related_name="learner_models"
    )
    concept = models.ForeignKey(
        KnowledgeBase, on_delete=models.CASCADE, related_name="learner_models"
    )
    proficiency = models.FloatField(default=0.40)
    learner_state = models.CharField(
        max_length=30, choices=STATE_CHOICES, default=STATE_NOT_ATTEMPTED
    )
    prerequisite_status = models.CharField(
        max_length=20, choices=PREREQ_CHOICES, default=PREREQ_MET
    )
    knowledge_gap = models.BooleanField(default=False)
    misconception = models.TextField(blank=True, default="")

    # Telemetry features used by ML models
    attempts_count = models.PositiveIntegerField(default=0)
    correct_count = models.PositiveIntegerField(default=0)
    avg_time_taken = models.FloatField(default=0.0)
    hint_requests = models.PositiveIntegerField(default=0)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ("learner", "concept")
        ordering = ["learner", "concept"]

    @property
    def accuracy(self) -> float:
        if self.attempts_count == 0:
            return 0.0
        return round(self.correct_count / self.attempts_count, 4)

    def __str__(self):
        return f"{self.learner.name} - {self.concept.concept} ({self.proficiency:.2f})"
