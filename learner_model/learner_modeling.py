"""
Bayesian Knowledge Tracing (BKT) and Prerequisite Verification Module.

Implements standard 4-parameter BKT:
- p_init: prior probability a learner already knows the concept (0.40)
- p_learn: probability of transitioning from unmastered to mastered after an opportunity
- p_guess: probability of answering correctly despite not mastering the concept
- p_slip: probability of answering incorrectly despite mastering the concept
"""

from dataclasses import dataclass
from typing import Optional, Tuple
from .models import LearnerModel


@dataclass
class BayesianKnowledgeTracer:
    """Computes posterior mastery probabilities using Bayesian Knowledge Tracing."""

    p_init: float = 0.40
    p_learn: float = 0.22
    p_guess: float = 0.20
    p_slip: float = 0.10

    def update(self, prior_mastery: float, is_correct: bool) -> float:
        """Return updated mastery probability P(L_{t+1}) clamped to [0.01, 0.99]."""
        p_l = max(0.01, min(0.99, float(prior_mastery)))

        if is_correct:
            numerator = p_l * (1.0 - self.p_slip)
            denominator = numerator + (1.0 - p_l) * self.p_guess
        else:
            numerator = p_l * self.p_slip
            denominator = numerator + (1.0 - p_l) * (1.0 - self.p_guess)

        posterior = numerator / denominator if denominator > 0 else p_l
        updated = posterior + (1.0 - posterior) * self.p_learn
        return round(max(0.01, min(0.99, updated)), 4)


def classify_mastery(proficiency: float, attempts_count: Optional[int] = None) -> str:
    """
    Classify concept state:
    - not_attempted when attempts_count == 0
    - mastered when proficiency >= 0.80
    - partially_understood when 0.50 <= proficiency < 0.80
    - knowledge_gap when proficiency < 0.50
    """
    if attempts_count is not None and attempts_count == 0:
        return LearnerModel.STATE_NOT_ATTEMPTED
    if proficiency >= 0.80:
        return LearnerModel.STATE_MASTERED
    if proficiency >= 0.50:
        return LearnerModel.STATE_PARTIAL
    return LearnerModel.STATE_GAP


def check_prerequisite_status(learner, concept) -> Tuple[str, str]:
    """
    Inspect whether the concept's prerequisite is mastered by the learner.

    Returns:
        (prerequisite_status, warning_message)
    """
    prereq = concept.prerequisite
    if prereq is None:
        return LearnerModel.PREREQ_MET, ""

    prereq_model = LearnerModel.objects.filter(learner=learner, concept=prereq).first()
    if prereq_model is None or prereq_model.attempts_count == 0:
        return (
            LearnerModel.PREREQ_MISSING,
            f"Prerequisite '{prereq.concept}' has not been attempted yet.",
        )
    if prereq_model.proficiency < 0.50:
        return (
            LearnerModel.PREREQ_MISSING,
            f"Missing prerequisite: '{prereq.concept}' mastery is {prereq_model.proficiency:.0%}.",
        )
    if prereq_model.proficiency < 0.70:
        return (
            LearnerModel.PREREQ_WEAK,
            f"Weak prerequisite: '{prereq.concept}' mastery is {prereq_model.proficiency:.0%}.",
        )
    return LearnerModel.PREREQ_MET, ""


def get_or_create_learner_model(learner, concept) -> LearnerModel:
    """
    Fetch existing LearnerModel or initialize an unattempted record with proficiency=0.40.
    Unattempted concepts are never flagged as knowledge gaps.
    """
    tracer = BayesianKnowledgeTracer()
    prereq_status, _prereq_note = check_prerequisite_status(learner, concept)
    model, created = LearnerModel.objects.get_or_create(
        learner=learner,
        concept=concept,
        defaults={
            "proficiency": tracer.p_init,
            "learner_state": LearnerModel.STATE_NOT_ATTEMPTED,
            "prerequisite_status": prereq_status,
            "knowledge_gap": prereq_status == LearnerModel.PREREQ_MISSING,
            "misconception": "",
        },
    )
    if not created:
        expected_gap = (
            prereq_status == LearnerModel.PREREQ_MISSING
            or (model.attempts_count >= 2 and model.proficiency < 0.50)
        )
        expected_state = classify_mastery(model.proficiency, attempts_count=model.attempts_count)
        changed_fields = []
        if model.prerequisite_status != prereq_status:
            model.prerequisite_status = prereq_status
            changed_fields.append("prerequisite_status")
        if model.knowledge_gap != expected_gap:
            model.knowledge_gap = expected_gap
            changed_fields.append("knowledge_gap")
        if model.learner_state != expected_state:
            model.learner_state = expected_state
            changed_fields.append("learner_state")
        if changed_fields:
            changed_fields.append("updated_at")
            model.save(update_fields=changed_fields)
    return model


def update_learner_model(
    learner,
    concept,
    is_correct: bool,
    time_taken: float = 15.0,
    hint_used: bool = False,
    misconception: str = "",
) -> LearnerModel:
    """
    Update BKT proficiency, learner state, prerequisite status, and knowledge gap flag
    after a learner answers an assessment question.
    Only concepts with >= 2 attempts and proficiency < 0.50 are marked as knowledge gaps.
    """
    tracer = BayesianKnowledgeTracer()
    model = get_or_create_learner_model(learner, concept)

    new_proficiency = tracer.update(model.proficiency, is_correct)
    prev_attempts = model.attempts_count
    total_attempts = prev_attempts + 1
    new_state = classify_mastery(new_proficiency, attempts_count=total_attempts)
    prereq_status, prereq_note = check_prerequisite_status(learner, concept)

    new_avg_time = ((model.avg_time_taken * prev_attempts) + float(time_taken)) / total_attempts

    model.proficiency = new_proficiency
    model.learner_state = new_state
    model.prerequisite_status = prereq_status
    model.knowledge_gap = (
        prereq_status == LearnerModel.PREREQ_MISSING
        or (total_attempts >= 2 and new_proficiency < 0.50)
    )
    model.attempts_count = total_attempts
    if is_correct:
        model.correct_count += 1
        if new_state == LearnerModel.STATE_MASTERED:
            model.misconception = ""
    else:
        combined_note = misconception or prereq_note
        if combined_note:
            model.misconception = combined_note
    model.avg_time_taken = round(new_avg_time, 2)
    if hint_used:
        model.hint_requests += 1

    model.save()
    return model
