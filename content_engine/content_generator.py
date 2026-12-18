"""
Pluggable Educational Content Generator.

- Mode A (default, offline): TemplateContentGenerator drawing directly on the
  KnowledgeBase and Question bank, adapting depth, vocabulary, and scaffolding.
- Mode B (optional): LLMContentGenerator enabled only when LLM_API_KEY is configured
  in .env; automatically falls back to Mode A if no key is set or the API call fails.
"""

from abc import ABC, abstractmethod
import json
from typing import Any, Dict, List, Optional

from django.conf import settings
import requests

from assessment.models import Question
from .content_requirement import ContentRequirement


class BaseContentGenerator(ABC):
    """Abstract base class for pluggable educational content generators."""

    mode_name: str = "base"

    @abstractmethod
    def generate(
        self, concept, requirement: ContentRequirement, learner=None
    ) -> Dict[str, Any]:
        """Generate structured educational content dictionary."""


class TemplateContentGenerator(BaseContentGenerator):
    """Mode A: Offline template-based generator grounded in KnowledgeBase."""

    mode_name = "mode_a_template"

    def _select_questions(self, concept, difficulty: str, limit: int = 3) -> List[Dict[str, Any]]:
        qs = list(
            Question.objects.filter(
                concept=concept, difficulty=difficulty, question_type=Question.TYPE_MCQ
            )[:limit]
        )
        if len(qs) < limit:
            extras = list(
                Question.objects.filter(
                    concept=concept, question_type=Question.TYPE_MCQ
                ).exclude(question_id__in=[q.question_id for q in qs])[: limit - len(qs)]
            )
            qs.extend(extras)

        return [
            {
                "question_id": q.question_id,
                "text": q.text,
                "options": q.options,
                "correct_answer": q.correct_answer,
                "explanation": q.explanation,
                "difficulty": q.difficulty,
            }
            for q in qs
        ]

    def generate(
        self, concept, requirement: ContentRequirement, learner=None
    ) -> Dict[str, Any]:
        base_expl = (
            concept.base_explanation.strip()
            if concept.base_explanation
            else f"{concept.concept} is a core concept under {concept.topic} ({concept.subject})."
        )
        base_example = (
            concept.worked_example.strip()
            if concept.worked_example
            else f"Worked Example for {concept.concept}: Apply {concept.learning_objective}"
        )
        base_remedial = (
            concept.remedial_activity.strip()
            if concept.remedial_activity
            else f"Review the fundamentals of {concept.concept} step-by-step and solve two low-difficulty drills."
        )
        base_summary = (
            concept.summary.strip()
            if concept.summary
            else f"Key Takeaway: {concept.learning_objective}"
        )

        prereq_note = ""
        if concept.prerequisite:
            prereq_note = f" Prerequisite link: builds directly on '{concept.prerequisite.concept}'."

        misconception_note = ""
        if requirement.misconception:
            misconception_note = f"\n\nTargeted Misconception Alert: {requirement.misconception}"

        # Adapt explanation depth and vocabulary to learner state
        if requirement.content_type == "remediation":
            explanation = (
                f"[Foundational Remediation | Step-by-Step Guide]\n"
                f"Learning Objective: {concept.learning_objective}\n\n"
                f"Let's break '{concept.concept}' down into simple, concrete steps:\n"
                f"{base_expl}\n\n"
                f"Why learners often get stuck: Pay close attention to definitions and boundary cases.{prereq_note}"
                f"{misconception_note}"
            )
            example = (
                f"[Guided Walkthrough - Low Complexity]\n"
                f"{base_example}\n\n"
                f"Step-by-Step Verification: Trace each line/step slowly before moving to independent practice."
            )
        elif requirement.content_type == "introduction":
            explanation = (
                f"[Concept Introduction | Accessible Overview]\n"
                f"Learning Objective: {concept.learning_objective}\n\n"
                f"{base_expl}{prereq_note}"
            )
            example = f"[Introductory Worked Example]\n{base_example}"
        elif requirement.content_type == "reinforcement":
            explanation = (
                f"[Concept Reinforcement | Deepening Understanding]\n"
                f"Current Mastery: {requirement.proficiency:.0%}. Objective: {concept.learning_objective}\n\n"
                f"{base_expl}\n\n"
                f"Focus Area: Connect the core rule to medium-difficulty problem patterns.{prereq_note}"
                f"{misconception_note}"
            )
            example = (
                f"[Applied Worked Example - Medium Difficulty]\n"
                f"{base_example}\n\n"
                f"Practice Tip: Identify the key pattern before computing or coding the solution."
            )
        elif requirement.content_type in ("advanced_practice", "assessment_preparation"):
            explanation = (
                f"[{requirement.content_type.replace('_', ' ').title()} | Rigorous Technical Depth]\n"
                f"Current Mastery: {requirement.proficiency:.0%}. Objective: {concept.learning_objective}\n\n"
                f"{base_expl}\n\n"
                f"Advanced Insight: Analyze edge cases, efficiency, and multi-step combinations involving {concept.concept}.{prereq_note}"
            )
            example = (
                f"[Challenge Worked Example - High Difficulty]\n"
                f"{base_example}\n\n"
                f"Extension: Consider how {concept.concept} behaves under edge conditions or combined constraints."
            )
        else:  # revision
            explanation = (
                f"[Concise Revision Brief]\n"
                f"Mastery Status: {requirement.proficiency:.0%} (Mastered).\n"
                f"Core Principle: {base_expl}"
            )
            example = f"[Quick Recall Example]\n{base_example}"

        summary = (
            f"Summary ({concept.concept} - {requirement.difficulty_level.title()} Level): "
            f"{base_summary}"
        )
        remedial_activity = (
            f"Remedial Activity ({concept.concept}): {base_remedial}"
        )

        practice_questions = self._select_questions(
            concept, requirement.difficulty_level, limit=3
        )

        return {
            "subject": concept.subject,
            "topic": concept.topic,
            "concept": concept.concept,
            "content_type": requirement.content_type,
            "difficulty_level": requirement.difficulty_level,
            "explanation": explanation,
            "example": example,
            "practice_questions": practice_questions,
            "summary": summary,
            "remedial_activity": remedial_activity,
            "generation_mode": self.mode_name,
        }


class LLMContentGenerator(BaseContentGenerator):
    """
    Mode B: Optional LLM API generator.
    Enabled only when LLM_API_KEY is configured in .env; falls back to Mode A on failure.
    """

    mode_name = "mode_b_llm"

    def __init__(self):
        self.fallback = TemplateContentGenerator()

    def generate(
        self, concept, requirement: ContentRequirement, learner=None
    ) -> Dict[str, Any]:
        api_key = getattr(settings, "LLM_API_KEY", "").strip()
        if not api_key:
            return self.fallback.generate(concept, requirement, learner=learner)

        api_url = (
            getattr(settings, "LLM_API_URL", "").strip()
            or "https://api.openai.com/v1/chat/completions"
        )
        model_name = getattr(settings, "LLM_MODEL", "gpt-4o-mini")

        prompt = (
            f"Generate personalized educational content as strict JSON with keys: "
            f"explanation, example, summary, remedial_activity.\n"
            f"Subject: {concept.subject}\nTopic: {concept.topic}\nConcept: {concept.concept}\n"
            f"Objective: {concept.learning_objective}\n"
            f"Content Type: {requirement.content_type}\nDifficulty: {requirement.difficulty_level}\n"
            f"Vocabulary: {requirement.vocabulary_level}\nDepth: {requirement.explanation_depth}"
        )

        try:
            resp = requests.post(
                api_url,
                headers={
                    "Authorization": f"Bearer {api_key}",
                    "Content-Type": "application/json",
                },
                json={
                    "model": model_name,
                    "messages": [{"role": "user", "content": prompt}],
                    "temperature": 0.4,
                },
                timeout=15,
            )
            resp.raise_for_status()
            payload = resp.json()
            raw_text = payload["choices"][0]["message"]["content"]
            parsed = json.loads(raw_text)

            template_data = self.fallback.generate(concept, requirement, learner=learner)
            template_data.update(
                {
                    "explanation": str(parsed.get("explanation") or template_data["explanation"]),
                    "example": str(parsed.get("example") or template_data["example"]),
                    "summary": str(parsed.get("summary") or template_data["summary"]),
                    "remedial_activity": str(
                        parsed.get("remedial_activity") or template_data["remedial_activity"]
                    ),
                    "generation_mode": self.mode_name,
                }
            )
            return template_data
        except Exception:
            # Automatic fallback to Mode A offline generator
            return self.fallback.generate(concept, requirement, learner=learner)


class AdaptiveContentGenerator:
    """Facade selecting Mode B when an API key is configured, otherwise Mode A."""

    def __init__(self, force_mode: Optional[str] = None):
        has_key = bool(getattr(settings, "LLM_API_KEY", "").strip())
        if force_mode == "mode_a" or not has_key:
            self.backend: BaseContentGenerator = TemplateContentGenerator()
        else:
            self.backend = LLMContentGenerator()

    def generate(
        self, concept, requirement: ContentRequirement, learner=None
    ) -> Dict[str, Any]:
        return self.backend.generate(concept, requirement, learner=learner)

