from django.contrib import messages
from django.shortcuts import get_object_or_404, render
from rest_framework import permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from accounts.decorators import role_required
from accounts.models import User
from knowledge.models import KnowledgeBase
from learner_model.learner_modeling import (
    get_or_create_learner_model,
    check_prerequisite_status,
)
from .adaptive_assessment import (
    process_assessment_submission,
    select_next_question,
    target_difficulty_for_learner,
)
from .models import Assessment, Question
from .serializers import AssessmentSerializer, QuestionSerializer


@role_required(User.ROLE_LEARNER)
def assessment_page(request, knowledge_id):
    """Interactive one-question-at-a-time adaptive assessment page with live timer."""
    learner = request.user.learner_profile
    concept = get_object_or_404(KnowledgeBase, pk=knowledge_id)
    lm = get_or_create_learner_model(learner, concept)
    prerequisite_status, prerequisite_warning = check_prerequisite_status(
    learner, concept
    )

    if prerequisite_status == "met":
      prerequisite_warning = ""

    feedback = None
    if request.method == "POST":
        question_id = request.POST.get("question_id")
        response_text = request.POST.get("response", "").strip()
        try:
            time_taken = float(request.POST.get("time_taken", 10.0))
        except (TypeError, ValueError):
            time_taken = 10.0

        question = get_object_or_404(Question, pk=question_id, concept=concept)
        if not response_text:
            messages.warning(request, "Please select or enter an answer before submitting.")
            current_question = question
        else:
            result = process_assessment_submission(
                learner=learner,
                question=question,
                response=response_text,
                time_taken=time_taken,
            )
            lm = result["learner_model"]
            feedback = {
                "submitted_question": question,
                "user_response": response_text,
                "is_correct": result["is_correct"],
                "score": result["score"],
                "correct_answer": result["correct_answer"],
                "explanation": result["explanation"],
                "misconception": result["misconception"],
                "adapted_content": result["adapted_content"],
                "next_question_id": result["next_question"].question_id if result["next_question"] else None,
            }
            current_question = result["next_question"]
    else:
        qid = request.GET.get("question_id")
        already_answered_ids = set(
            Assessment.objects.filter(learner=learner, question__concept=concept).values_list(
                "question_id", flat=True
            )
        )
        candidate = (
            Question.objects.filter(pk=qid, concept=concept).exclude(question_id__in=already_answered_ids).first()
            if qid
            else None
        )
        current_question = candidate or select_next_question(learner, concept)

    target_difficulty = target_difficulty_for_learner(learner, concept)
    recent_attempts = Assessment.objects.filter(
        learner=learner, question__concept=concept
    )[:5]

    return render(
        request,
        "assessment/assessment_page.html",
        {
            "concept": concept,
            "learner_model": lm,
            "target_difficulty": target_difficulty,
            "question": current_question,
            "feedback": feedback,
            "recent_attempts": recent_attempts,
            "prerequisite_warning": prerequisite_warning,
        },
    )


class SubmitAssessmentAPI(APIView):
    """DRF endpoint for adaptive assessment submission."""

    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        if request.user.role != User.ROLE_LEARNER or not hasattr(request.user, "learner_profile"):
            return Response(
                {"detail": "Only learners can submit assessments."},
                status=status.HTTP_403_FORBIDDEN,
            )
        question_id = request.data.get("question_id")
        response_text = str(request.data.get("response", "")).strip()
        time_taken = float(request.data.get("time_taken", 10.0))

        question = get_object_or_404(Question, pk=question_id)
        if not response_text:
            return Response(
                {"detail": "Response cannot be empty."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        result = process_assessment_submission(
            learner=request.user.learner_profile,
            question=question,
            response=response_text,
            time_taken=time_taken,
        )
        return Response(
            {
                "assessment": AssessmentSerializer(result["assessment"]).data,
                "is_correct": result["is_correct"],
                "correct_answer": result["correct_answer"],
                "explanation": result["explanation"],
                "misconception": result["misconception"],
                "updated_proficiency": result["learner_model"].proficiency,
                "updated_state": result["learner_model"].learner_state,
                "knowledge_gap": result["learner_model"].knowledge_gap,
                "next_question": (
                    QuestionSerializer(result["next_question"]).data
                    if result["next_question"]
                    else None
                ),
            },
            status=status.HTTP_201_CREATED,
        )
