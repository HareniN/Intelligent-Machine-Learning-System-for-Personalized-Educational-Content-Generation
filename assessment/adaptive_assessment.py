"""
Adaptive Assessment Engine.

Selects unanswered questions matching the learner's current LearnerModel state
difficulty, evaluates responses (MCQ and short answer), updates BKT mastery in
LearnerModel, classifies misconceptions, triggers adaptive content regeneration,
and picks the follow-up question.
"""

from typing import Any, Dict, List, Optional

from accounts.models import Learner
from content_engine.content_validator import generate_and_save_validated_content
from knowledge.models import KnowledgeBase
from learner_model.learner_modeling import (
    get_or_create_learner_model,
    update_learner_model,
)
from learner_model.models import LearnerModel
from .misconception import classify_misconception, tokenize_and_stem
from .models import Assessment, Question


DIFFICULTY_ORDER = [Question.DIFF_LOW, Question.DIFF_MEDIUM, Question.DIFF_HIGH]


def target_difficulty_for_learner(
    learner: Learner,
    concept: KnowledgeBase,
    last_is_correct: Optional[bool] = None,
) -> str:
    lm = get_or_create_learner_model(learner, concept)

    if lm.learner_state == LearnerModel.STATE_MASTERED:
        target = Question.DIFF_HIGH
    elif lm.learner_state == LearnerModel.STATE_PARTIAL:
        target = Question.DIFF_MEDIUM
    else:
        target = Question.DIFF_LOW

    if last_is_correct is False:
        if target == Question.DIFF_HIGH:
            return Question.DIFF_MEDIUM
        if target == Question.DIFF_MEDIUM:
            return Question.DIFF_LOW

    return target

def select_next_question(
    learner: Learner,
    concept: KnowledgeBase,
    exclude_question_ids: Optional[List[int]] = None,
    last_is_correct: Optional[bool] = None,
) -> Optional[Question]:
    """
    Select an unanswered Question matching the learner's current state difficulty.
    Excludes all questions already answered by this learner on this concept.
    """
    desired_diff = target_difficulty_for_learner(learner, concept, last_is_correct)
    exclude_ids = set(exclude_question_ids or [])

    answered_ids = set(
        Assessment.objects.filter(
            learner=learner, question__concept=concept
        ).values_list("question_id", flat=True)
    )
    blocked_ids = answered_ids | exclude_ids

    desired_idx = DIFFICULTY_ORDER.index(desired_diff)
    fallback_order = [desired_diff] + [
        d
        for _, d in sorted(
            enumerate(DIFFICULTY_ORDER), key=lambda x: abs(x[0] - desired_idx)
        )
        if d != desired_diff
    ]

    for diff in fallback_order:
        q = (
            Question.objects.filter(concept=concept, difficulty=diff)
            .exclude(question_id__in=blocked_ids)
            .order_by("question_id")
            .first()
        )
        if q:
            return q

    return None



def evaluate_response(question: Question, response: str) -> bool:
    """Evaluate MCQ or short-answer response."""
    resp_clean = (response or "").strip()
    corr_clean = (question.correct_answer or "").strip()
    if not resp_clean:
        return False

    if question.question_type == Question.TYPE_MCQ:
        return resp_clean.lower() == corr_clean.lower()

    if resp_clean.lower() == corr_clean.lower():
        return True

    resp_stems = tokenize_and_stem(resp_clean)
    corr_stems = tokenize_and_stem(corr_clean)
    if not corr_stems:
        return False
    overlap = len(resp_stems & corr_stems) / len(corr_stems)
    return overlap >= 0.70


def process_assessment_submission(
    learner: Learner,
    question: Question,
    response: str,
    time_taken: float = 10.0,
    hint_used: bool = False,
) -> Dict[str, Any]:
    """
    Execute the full adaptive assessment feedback loop:
    evaluate -> record Assessment -> detect misconception -> update BKT LearnerModel
    -> update learner's current_topic -> regenerate adaptive content -> select follow-up Question.
    """
    is_correct = evaluate_response(question, response)
    prior_attempts = Assessment.objects.filter(learner=learner, question=question).count()
    attempts = prior_attempts + 1
    score = 100.0 if is_correct else 0.0

    misconception_info = {"category": "", "detail": ""}
    if not is_correct:
        misconception_info = classify_misconception(learner, question, response)

    assessment = Assessment.objects.create(
        learner=learner,
        topic=question.concept.topic,
        question=question,
        response=response,
        is_correct=is_correct,
        score=score,
        time_taken=round(max(0.5, float(time_taken)), 2),
        attempts=attempts,
        detected_misconception=misconception_info["category"],
    )

    updated_lm = update_learner_model(
        learner=learner,
        concept=question.concept,
        is_correct=is_correct,
        time_taken=time_taken,
        hint_used=hint_used,
        misconception=misconception_info["detail"],
    )

    if question.concept.subject == learner.subject and learner.current_topic != question.concept.topic:
        learner.current_topic = question.concept.topic
        learner.save(update_fields=["current_topic"])

    # Regenerate personalized content matching the updated LearnerModel state
    adapted_content, validation = generate_and_save_validated_content(
        learner=learner,
        concept=question.concept,
        hint_requested=False,
    )

    next_question = select_next_question(
        learner=learner,
        concept=question.concept,
        exclude_question_ids=[question.question_id],
        last_is_correct=is_correct,
    )

    return {
        "assessment": assessment,
        "is_correct": is_correct,
        "score": score,
        "explanation": question.explanation,
        "correct_answer": question.correct_answer,
        "misconception": misconception_info,
        "learner_model": updated_lm,
        "adapted_content": adapted_content,
        "content_validation": validation,
        "next_question": next_question,
    }
