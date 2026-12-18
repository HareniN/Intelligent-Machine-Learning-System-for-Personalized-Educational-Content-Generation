"""
Content Requirement Decision Module.

Maps a learner's BKT mastery state and attempt history to the required
content_type, difficulty_level, vocabulary_level, explanation_depth, and
human-readable selection reason.
"""

from dataclasses import dataclass
from learner_model.learner_modeling import get_or_create_learner_model
from learner_model.models import LearnerModel


@dataclass
class ContentRequirement:
    content_type: str
    difficulty_level: str
    vocabulary_level: str
    explanation_depth: str
    reason: str
    proficiency: float
    learner_state: str
    prerequisite_status: str
    misconception: str


def determine_content_requirement(
    learner, concept, hint_requested: bool = False
) -> ContentRequirement:
    """
    Decide content_type and difficulty from the learner's LearnerModel state:
    - knowledge_gap -> remediation (low)
    - partially_understood -> reinforcement (medium)
    - mastered -> advanced_practice (high)
    - not_attempted -> introduction (low)
    """
    lm = get_or_create_learner_model(learner, concept)
    proficiency = lm.proficiency
    state = lm.learner_state
    prereq_status = lm.prerequisite_status
    pct_str = f"{round(proficiency * 100)}%"

    if hint_requested:
        content_type = "remediation"
        difficulty = "low"
        vocab = "foundational"
        depth = "step_by_step_scaffolded"
        reason = (
            f"Remedial content because you requested an additional explanation "
            f"(your mastery in {concept.concept} is {pct_str})."
        )
    elif state == LearnerModel.STATE_NOT_ATTEMPTED or lm.attempts_count == 0:
        content_type = "introduction"
        difficulty = "low"
        vocab = "accessible"
        depth = "guided_overview"
        reason = (
            f"Introductory content because {concept.concept} is not yet attempted "
            f"(starting mastery is {pct_str})."
        )
    elif state == LearnerModel.STATE_GAP:
        content_type = "remediation"
        difficulty = "low"
        vocab = "foundational"
        depth = "step_by_step_scaffolded"
        reason = (
            f"Remedial content because your mastery in {concept.concept} is {pct_str} "
            f"(Knowledge Gap)."
        )
    elif state == LearnerModel.STATE_PARTIAL:
        content_type = "reinforcement"
        difficulty = "medium"
        vocab = "standard"
        depth = "balanced_with_examples"
        reason = (
            f"Reinforcement content because your mastery in {concept.concept} is {pct_str} "
            f"(Partially Understood)."
        )
    else:
        content_type = "advanced_practice"
        difficulty = "high"
        vocab = "technical"
        depth = "deep_rigorous"
        reason = (
            f"Advanced practice content because your mastery in {concept.concept} is {pct_str} "
            f"(Mastered)."
        )

    return ContentRequirement(
        content_type=content_type,
        difficulty_level=difficulty,
        vocabulary_level=vocab,
        explanation_depth=depth,
        reason=reason,
        proficiency=proficiency,
        learner_state=state,
        prerequisite_status=prereq_status,
        misconception=lm.misconception,
    )
