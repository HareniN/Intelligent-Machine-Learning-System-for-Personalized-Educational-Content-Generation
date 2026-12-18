
from django import forms
from .models import KnowledgeBase


class KnowledgeBaseForm(forms.ModelForm):
    class Meta:
        model = KnowledgeBase
        fields = [
            "subject",
            "topic",
            "concept",
            "prerequisite",
            "learning_objective",
            "base_explanation",
            "worked_example",
            "remedial_activity",
            "summary",
            "keywords",
        ]
        widgets = {
            "learning_objective": forms.Textarea(attrs={"rows": 3}),
            "base_explanation": forms.Textarea(attrs={"rows": 4}),
            "worked_example": forms.Textarea(attrs={"rows": 3}),
            "remedial_activity": forms.Textarea(attrs={"rows": 3}),
            "summary": forms.Textarea(attrs={"rows": 3}),
        }
