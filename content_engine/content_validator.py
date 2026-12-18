"""
Content Validation and Regeneration Module.

Validates generated content against:
1. Concept exists in the Knowledge Base
2. Topic alignment
3. Difficulty matches target level
4. Practice question answers are valid (correct option present in options)
5. No empty or duplicate sections

Invalid content is regenerated up to 3 times. If it still fails, it is saved
with status='pending' for teacher review.
"""

import time
from typing import Any, Dict, List, Optional, Tuple

from knowledge.models import KnowledgeBase
from .content_generator import AdaptiveContentGenerator
from .content_requirement import determine_content_requirement
from .models import LearningContent


VALID_DIFFICULTIES = {"low", "medium", "high"}


def validate_content(
    content_data: Dict[str, Any],
    target_concept: KnowledgeBase,
    target_difficulty: str,
) -> Dict[str, Any]:
    """
    Validate generated educational content and return {"is_valid": bool, "issues": list[str]}.
    """
    issues: List[str] = []

    # 1. Concept exists in Knowledge Base
    concept_name = (content_data.get("concept") or "").strip()
    kb_entry = KnowledgeBase.objects.filter(
        knowledge_id=target_concept.knowledge_id, concept=concept_name
    ).first()
    if kb_entry is None:
        issues.append(f"Concept '{concept_name}' does not match Knowledge Base entry.")

    # 2. Topic alignment`r`n    topic = (content_data.get("topic") or "").strip()
    topic = (content_data.get("topic") or "").strip()

    if topic != target_concept.topic:
       issues.append(
        f"Topic mismatch: expected '{target_concept.topic}', got '{topic}'."
    )

    # 3. Difficulty matches target level
    difficulty = (content_data.get("difficulty_level") or "").strip().lower()
    if difficulty not in VALID_DIFFICULTIES or difficulty != target_difficulty.lower():
        issues.append(
            f"Difficulty mismatch: expected '{target_difficulty}', got '{difficulty}'."
        )

    # 4. Practice question answer validity
    questions = content_data.get("practice_questions") or []
    if not isinstance(questions, list) or len(questions) == 0:
        issues.append("At least one practice question is required.")
    else:
        for idx, q in enumerate(questions, start=1):
            q_text = (q.get("text") or "").strip()
            options = q.get("options") or []
            correct = (q.get("correct_answer") or "").strip()
            if not q_text:
                issues.append(f"Practice question #{idx} has empty text.")
            if not correct:
                issues.append(f"Practice question #{idx} has empty correct_answer.")
            if isinstance(options, list) and len(options) > 0:
                if len(options) < 2:
                    issues.append(f"Practice question #{idx} must have at least 2 options.")
                if correct not in options:
                    issues.append(
                        f"Practice question #{idx} correct_answer '{correct}' is not among options."
                    )

    # 5. No empty or duplicate sections
    sections = {
        "explanation": (content_data.get("explanation") or "").strip(),
        "example": (content_data.get("example") or "").strip(),
        "summary": (content_data.get("summary") or "").strip(),
        "remedial_activity": (content_data.get("remedial_activity") or "").strip(),
    }
    for name, value in sections.items():
        if not value:
            issues.append(f"Section '{name}' is empty.")

    non_empty_values = [v for v in sections.values() if v]
    if len(set(non_empty_values)) < len(non_empty_values):
        issues.append("Duplicate content detected across sections.")

    return {"is_valid": len(issues) == 0, "issues": issues}


def generate_and_save_validated_content(
    learner,
    concept: KnowledgeBase,
    hint_requested: bool = False,
    generator: Optional[Any] = None,
    max_retries: int = 3,
) -> Tuple[LearningContent, Dict[str, Any]]:
    """
    Generate personalized content, validate it, and regenerate up to 3 times if invalid.
    If still invalid after max_retries, mark status='pending' for teacher review.
    """
    requirement = determine_content_requirement(learner, concept, hint_requested=hint_requested)
    gen = generator or AdaptiveContentGenerator()

    start = time.perf_counter()
    last_data: Dict[str, Any] = {}
    last_validation: Dict[str, Any] = {"is_valid": False, "issues": ["Not generated."]}

    for _attempt in range(max_retries):
        last_data = gen.generate(concept, requirement, learner=learner)
        last_validation = validate_content(
            last_data, target_concept=concept, target_difficulty=requirement.difficulty_level
        )
        if last_validation["is_valid"]:
            break

    elapsed_ms = round((time.perf_counter() - start) * 1000.0, 2)

    status = (
        LearningContent.STATUS_APPROVED
        if last_validation["is_valid"]
        else LearningContent.STATUS_PENDING
    )

    saved = LearningContent.objects.create(
        learner=learner,
        topic=concept.topic,
        concept=concept,
        content_type=last_data.get("content_type", requirement.content_type),
        difficulty_level=last_data.get("difficulty_level", requirement.difficulty_level),
        explanation=last_data.get("explanation", ""),
        example=last_data.get("example", ""),
        practice_questions=last_data.get("practice_questions", []),
        summary=last_data.get("summary", ""),
        remedial_activity=last_data.get("remedial_activity", ""),
        status=status,
        is_valid=last_validation["is_valid"],
        validation_issues=last_validation["issues"],
        generation_mode=last_data.get("generation_mode", "mode_a_template"),
        generation_time_ms=elapsed_ms,
    )

    return saved, last_validation

