
from django.db import models


class KnowledgeBase(models.Model):
    """Domain knowledge concept entry."""

    knowledge_id = models.AutoField(primary_key=True)
    subject = models.CharField(max_length=120)
    topic = models.CharField(max_length=150)
    concept = models.CharField(max_length=150, unique=True)
    prerequisite = models.ForeignKey(
        "self",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="dependent_concepts",
    )
    learning_objective = models.TextField()

    # Offline Mode A template enrichment fields
    base_explanation = models.TextField(blank=True, default="")
    worked_example = models.TextField(blank=True, default="")
    remedial_activity = models.TextField(blank=True, default="")
    summary = models.TextField(blank=True, default="")
    keywords = models.CharField(max_length=300, blank=True, default="")

    class Meta:
        ordering = ["subject", "topic", "knowledge_id"]
        verbose_name_plural = "Knowledge Base Entries"

    def __str__(self):
        return f"{self.subject} | {self.topic} | {self.concept}"
