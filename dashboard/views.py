import json
from pathlib import Path

from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Avg, Count, Q
from django.shortcuts import get_object_or_404, redirect, render

from accounts.decorators import role_required
from accounts.models import Learner, Teacher, User
from assessment.models import Assessment, Question
from content_engine.content_requirement import determine_content_requirement
from content_engine.content_validator import generate_and_save_validated_content
from content_engine.models import LearningContent
from content_engine.recommender import recommend_topics_for_learner
from knowledge.forms import KnowledgeBaseForm
from knowledge.models import KnowledgeBase
from learner_model.learner_modeling import (
    get_or_create_learner_model,
    check_prerequisite_status,
)
from learner_model.ml_models import assign_learner_cluster, predict_next_score
from learner_model.models import LearnerModel


@login_required
def home_view(request):
    """Redirect authenticated users to their role-specific landing dashboard."""
    if request.user.role == User.ROLE_ADMIN:
        return redirect("dashboard:admin_dashboard")
    if request.user.role == User.ROLE_TEACHER:
        return redirect("dashboard:teacher_dashboard")
    return redirect("dashboard:learner_dashboard")


# ==================== LEARNER VIEWS ====================


@role_required(User.ROLE_LEARNER)
def learner_dashboard(request):
    learner = request.user.learner_profile
    subject_concepts = list(
        KnowledgeBase.objects.filter(subject=learner.subject)
        .select_related("prerequisite")
        .order_by("knowledge_id")
    )
    models_map = {
        lm.concept_id: lm
        for lm in LearnerModel.objects.filter(learner=learner).select_related(
            "concept", "concept__prerequisite"
        )
    }

    concept_labels = []
    concept_scores = []
    concept_states = []
    gap_alerts = []
    prereq_warnings = []
    total_prof = 0.0

    for concept in subject_concepts:
        lm = models_map.get(concept.knowledge_id)
        is_attempted = bool(lm and lm.attempts_count > 0)
        prof = lm.proficiency if lm else 0.40
        state = lm.learner_state if is_attempted else LearnerModel.STATE_NOT_ATTEMPTED

        total_prof += prof
        concept_labels.append(concept.concept)
        concept_scores.append(round(prof * 100, 1))
        concept_states.append(state)

        if is_attempted and lm.attempts_count >= 2 and lm.proficiency < 0.50:
            gap_alerts.append(lm)
        elif (
            is_attempted
            and lm.proficiency >= 0.50
            and lm.prerequisite_status in (LearnerModel.PREREQ_MISSING, LearnerModel.PREREQ_WEAK)
            and concept.prerequisite is not None
        ):
            prereq_lm = models_map.get(concept.prerequisite_id)
            prereq_prof = round((prereq_lm.proficiency if prereq_lm else 0.40) * 100)
            prereq_warnings.append(
                {
                    "model": lm,
                    "concept": concept,
                    "prerequisite": concept.prerequisite,
                    "concept_proficiency": round(lm.proficiency * 100),
                    "prereq_proficiency": prereq_prof,
                    "prereq_attempted": bool(prereq_lm and prereq_lm.attempts_count > 0),
                }
            )

    overall_progress = round((total_prof / len(subject_concepts)) * 100, 1) if subject_concepts else 0.0
    subject_assessments = list(
        Assessment.objects.filter(
            learner=learner, question__concept__subject=learner.subject
        ).select_related("question__concept")[:6]
    )
    recent_assessments = subject_assessments or list(
        Assessment.objects.filter(learner=learner).select_related("question__concept")[:6]
    )

    valid_topics = [c.topic for c in subject_concepts]
    if learner.current_topic and learner.current_topic in valid_topics:
        current_topic = learner.current_topic
    elif subject_assessments:
        current_topic = subject_assessments[0].topic
    elif subject_concepts:
        current_topic = subject_concepts[0].topic
    else:
        current_topic = "General"

    if current_topic != learner.current_topic and current_topic in valid_topics:
        learner.current_topic = current_topic
        learner.save(update_fields=["current_topic"])

    recommendations = recommend_topics_for_learner(learner, limit=4, subject=learner.subject)
    suggested_contents = list(
        LearningContent.objects.filter(
            Q(learner=learner) | Q(learner__isnull=True),
            concept__subject=learner.subject,
            status=LearningContent.STATUS_APPROVED,
        )
        .select_related("concept")
        .order_by("-generated_at")[:4]
    )

    # Compute ML cluster and next-score prediction from learner telemetry
    attempted = [lm for lm in models_map.values() if lm.attempts_count > 0]
    if attempted:
        avg_acc = sum(lm.accuracy for lm in attempted) / len(attempted)
        avg_time = sum(lm.avg_time_taken for lm in attempted) / len(attempted)
        avg_att = sum(lm.attempts_count for lm in attempted) / len(attempted)
        avg_hints = sum(lm.hint_requests for lm in attempted) / len(attempted)
    else:
        avg_acc, avg_time, avg_att, avg_hints = 0.40, 20.0, 1.0, 0.0

    ml_cluster = assign_learner_cluster(avg_acc, avg_time, avg_att, avg_hints)
    predicted_score = predict_next_score(avg_acc, avg_time, avg_att, avg_hints)

    return render(
        request,
        "dashboard/learner_dashboard.html",
        {
            "learner": learner,
            "overall_progress": overall_progress,
            "current_topic": current_topic,
            "concept_labels_json": json.dumps(concept_labels),
            "concept_scores_json": json.dumps(concept_scores),
            "concept_states_json": json.dumps(concept_states),
            "gap_alerts": gap_alerts,
            "prereq_warnings": prereq_warnings,
            "recommendations": recommendations,
            "recent_assessments": recent_assessments,
            "suggested_contents": suggested_contents,
            "ml_cluster": ml_cluster,
            "predicted_score": predicted_score,
        },
    )


@role_required(User.ROLE_LEARNER)
def subject_select_view(request):
    learner = request.user.learner_profile
    available_subjects = list(
        KnowledgeBase.objects.values_list("subject", flat=True).distinct().order_by("subject")
    )

    if request.method == "POST":
        chosen_subject = request.POST.get("subject", "").strip()
        if chosen_subject in available_subjects:
            first_concept = (
                KnowledgeBase.objects.filter(subject=chosen_subject)
                .order_by("knowledge_id")
                .first()
            )
            learner.subject = chosen_subject
            learner.current_topic = first_concept.topic if first_concept else ""
            learner.save(update_fields=["subject", "current_topic"])
            messages.success(
                request,
                f"Active learning subject updated to {chosen_subject} (Current Topic reset to {learner.current_topic}).",
            )
            return redirect("dashboard:subject_select")

    selected_subject = request.GET.get("subject", learner.subject)
    if selected_subject not in available_subjects and available_subjects:
        selected_subject = available_subjects[0]

    concepts = KnowledgeBase.objects.filter(subject=selected_subject).select_related("prerequisite")
    models_map = {
        lm.concept_id: lm
        for lm in LearnerModel.objects.filter(learner=learner, concept__subject=selected_subject)
    }

    topics_grouped = {}
    for c in concepts:
        lm = models_map.get(c.knowledge_id)
        is_attempted = bool(lm and lm.attempts_count > 0)
        topics_grouped.setdefault(c.topic, []).append(
            {"concept": c, "model": lm, "is_attempted": is_attempted}
        )

    return render(
        request,
        "dashboard/subject_select.html",
        {
            "learner": learner,
            "available_subjects": available_subjects,
            "selected_subject": selected_subject,
            "topics_grouped": topics_grouped,
        },
    )




@role_required(User.ROLE_LEARNER)
def personalized_content_view(request, knowledge_id):
    learner = request.user.learner_profile
    concept = get_object_or_404(KnowledgeBase, pk=knowledge_id)

    lm = get_or_create_learner_model(learner, concept)

    prerequisite_status, prerequisite_warning = check_prerequisite_status(
        learner, concept
    )

    if prerequisite_status == "met":
        prerequisite_warning = ""

    hint_requested = False

    if request.method == "POST":
        action = request.POST.get("action", "")

        if action == "additional_explanation":
            hint_requested = True
            lm.hint_requests += 1
            lm.save(update_fields=["hint_requests", "updated_at"])

            content, validation = generate_and_save_validated_content(
                learner,
                concept,
                hint_requested=True,
            )

            messages.info(
                request,
                "Generated additional step-by-step explanation tailored to your current level.",
            )

        elif action == "regenerate":
            content, validation = generate_and_save_validated_content(
                learner,
                concept,
                hint_requested=False,
            )

            messages.success(
                request,
                "Refreshed personalized learning content.",
            )

        else:
            content, validation = generate_and_save_validated_content(
                learner,
                concept,
            )

        requirement = determine_content_requirement(
            learner,
            concept,
            hint_requested=hint_requested,
        )

    else:
        requirement = determine_content_requirement(
            learner,
            concept,
            hint_requested=False,
        )

        content = (
            LearningContent.objects.filter(
                learner=learner,
                concept=concept,
            )
            .order_by("-generated_at")
            .first()
        )

        latest_shared = (
            LearningContent.objects.filter(
                learner__isnull=True,
                concept=concept,
                status="approved",
            )
            .order_by("-generated_at")
            .first()
        )

        needs_fresh = (
            content is None
            or request.GET.get("refresh") == "1"
            or content.content_type != requirement.content_type
            or content.difficulty_level != requirement.difficulty_level
            or content.generated_at < lm.updated_at
            or (
                latest_shared is not None
                and content.generated_at < latest_shared.generated_at
                and content.reviewed_by_id is None
            )
        )

        if needs_fresh:
            content, validation = generate_and_save_validated_content(
                learner,
                concept,
                hint_requested=False,
            )
        else:
            validation = {
                "is_valid": content.is_valid,
                "issues": content.validation_issues,
            }

    return render(
        request,
        "dashboard/personalized_content.html",
        {
            "learner": learner,
            "concept": concept,
            "learner_model": lm,
            "requirement": requirement,
            "mastery_pct": round(lm.proficiency * 100),
            "content": content,
            "validation": validation,
            "prerequisite_warning": prerequisite_warning,
        },
    )

@role_required(User.ROLE_LEARNER)
def progress_report_view(request):
    learner = request.user.learner_profile

    learner_models = list(
        LearnerModel.objects.filter(learner=learner)
        .select_related("concept", "concept__prerequisite")
        .order_by("proficiency")
    )

    if learner_models:
        overall_pct = round(
            sum(model.proficiency for model in learner_models)
            / len(learner_models)
            * 100,
            1,
        )
    else:
        overall_pct = 0

    knowledge_gaps = []

    for model in learner_models:
        if model.knowledge_gap:
            latest_misconception = (
                Assessment.objects.filter(
                    learner=learner,
                    question__concept=model.concept,
                )
                .exclude(detected_misconception="")
                .order_by("-assessment_id")
                .first()
            )

            knowledge_gaps.append(
                {
                    "concept": model.concept,
                    "proficiency": model.proficiency,
                    "misconception": (
                        latest_misconception.detected_misconception
                        if latest_misconception
                        else ""
                    ),
                }
            )

    recommendations = recommend_topics_for_learner(
        learner,
        limit=4,
        subject=learner.subject,
    )

    teacher_feedback_items = (
        LearningContent.objects.filter(
            learner=learner,
            reviewed_by__isnull=False,
        )
        .exclude(teacher_feedback="")
        .select_related("concept", "reviewed_by")
        .order_by("-generated_at")[:10]
    )

    recent_assessments = (
        Assessment.objects.filter(learner=learner)
        .select_related("question", "question__concept")
        .order_by("-assessment_id")[:10]
    )

    return render(
        request,
        "dashboard/progress_report.html",
        {
            "learner": learner,
            "overall_pct": overall_pct,
            "learner_models": learner_models,
            "knowledge_gaps": knowledge_gaps,
            "recommendations": recommendations,
            "teacher_feedback_items": teacher_feedback_items,
            "recent_assessments": recent_assessments,
        },
    )


@role_required(User.ROLE_TEACHER)
def teacher_dashboard(request):
    subject_filter = request.GET.get("subject", "").strip()
    query = request.GET.get("q", "").strip()

    learners_qs = Learner.objects.all().order_by("name")
    if subject_filter:
        learners_qs = learners_qs.filter(subject=subject_filter)
    if query:
        learners_qs = learners_qs.filter(Q(name__icontains=query) | Q(email__icontains=query))

    learner_rows = []
    for l_obj in learners_qs:
        models = list(LearnerModel.objects.filter(learner=l_obj))
        avg_prof = round(sum(m.proficiency for m in models) / len(models) * 100, 1) if models else 0.0
        gaps = sum(1 for m in models if m.knowledge_gap)
        attempts = Assessment.objects.filter(learner=l_obj).count()
        learner_rows.append(
            {
                "learner": l_obj,
                "avg_proficiency": avg_prof,
                "gap_count": gaps,
                "assessment_count": attempts,
            }
        )

    pending_count = LearningContent.objects.filter(status=LearningContent.STATUS_PENDING).count()
    subjects = list(KnowledgeBase.objects.values_list("subject", flat=True).distinct())

    return render(
        request,
        "dashboard/teacher_dashboard.html",
        {
            "learner_rows": learner_rows,
            "pending_count": pending_count,
            "subjects": subjects,
            "subject_filter": subject_filter,
            "query": query,
        },
    )


@role_required(User.ROLE_TEACHER)
def teacher_learner_detail(request, learner_id):
    learner = get_object_or_404(Learner, pk=learner_id)
    models = list(
        LearnerModel.objects.filter(learner=learner)
        .select_related("concept", "concept__prerequisite")
        .order_by("proficiency")
    )
    assessments = list(
        Assessment.objects.filter(learner=learner).select_related("question__concept")[:20]
    )
    avg_prof = round(sum(m.proficiency for m in models) / len(models) * 100, 1) if models else 0.0

    return render(
        request,
        "dashboard/teacher_learner_detail.html",
        {
            "learner": learner,
            "learner_models": models,
            "assessments": assessments,
            "avg_proficiency": avg_prof,
        },
    )


@role_required(User.ROLE_TEACHER)
def teacher_analytics(request):
    concept_stats = (
        LearnerModel.objects.values("concept__concept", "concept__subject")
        .annotate(
            avg_prof=Avg("proficiency"),
            gap_count=Count("model_id", filter=Q(knowledge_gap=True)),
            total_learners=Count("model_id"),
        )
        .order_by("avg_prof")
    )

    concept_labels = [row["concept__concept"] for row in concept_stats[:12]]
    concept_avgs = [round(row["avg_prof"] * 100, 1) for row in concept_stats[:12]]
    concept_gaps = [row["gap_count"] for row in concept_stats[:12]]

    state_counts = {
        "Mastered": LearnerModel.objects.filter(learner_state=LearnerModel.STATE_MASTERED).count(),
        "Partially Understood": LearnerModel.objects.filter(
            learner_state=LearnerModel.STATE_PARTIAL
        ).count(),
        "Knowledge Gap": LearnerModel.objects.filter(learner_state=LearnerModel.STATE_GAP).count(),
    }

    misconception_rows = (
        Assessment.objects.exclude(detected_misconception="")
        .values("detected_misconception")
        .annotate(cnt=Count("assessment_id"))
        .order_by("-cnt")
    )
    misc_labels = [r["detected_misconception"].replace("_", " ").title() for r in misconception_rows]
    misc_counts = [r["cnt"] for r in misconception_rows]

    return render(
        request,
        "dashboard/teacher_analytics.html",
        {
            "concept_stats": concept_stats,
            "concept_labels_json": json.dumps(concept_labels),
            "concept_avgs_json": json.dumps(concept_avgs),
            "concept_gaps_json": json.dumps(concept_gaps),
            "state_labels_json": json.dumps(list(state_counts.keys())),
            "state_values_json": json.dumps(list(state_counts.values())),
            "misc_labels_json": json.dumps(misc_labels),
            "misc_counts_json": json.dumps(misc_counts),
        },
    )


@role_required(User.ROLE_TEACHER)
def teacher_content_review(request):
    if request.method == "POST":
        content_id = request.POST.get("content_id")
        decision = request.POST.get("decision")
        feedback_text = request.POST.get("teacher_feedback", "").strip()
        content_obj = get_object_or_404(LearningContent, pk=content_id)

        if decision == "approve":
            content_obj.status = LearningContent.STATUS_APPROVED
        elif decision == "reject":
            content_obj.status = LearningContent.STATUS_REJECTED
        content_obj.teacher_feedback = feedback_text
        if hasattr(request.user, "teacher_profile"):
            content_obj.reviewed_by = request.user.teacher_profile
        content_obj.save()
        messages.success(
            request,
            f"Content #{content_obj.content_id} marked as {content_obj.get_status_display()}.",
        )
        return redirect("dashboard:teacher_content_review")

    status_filter = request.GET.get("status", "all")
    qs = LearningContent.objects.select_related("concept", "learner", "reviewed_by").all()
    if status_filter in (
        LearningContent.STATUS_PENDING,
        LearningContent.STATUS_APPROVED,
        LearningContent.STATUS_REJECTED,
    ):
        qs = qs.filter(status=status_filter)

    return render(
        request,
        "dashboard/teacher_content_review.html",
        {
            "contents": qs[:40],
            "status_filter": status_filter,
        },
    )


# ==================== ADMINISTRATOR VIEWS ====================


@role_required(User.ROLE_ADMIN)
def admin_dashboard(request):
    total_users = User.objects.count()
    learner_count = Learner.objects.count()
    teacher_count = Teacher.objects.count()
    admin_count = User.objects.filter(role=User.ROLE_ADMIN).count()

    total_content = LearningContent.objects.count()
    valid_content = LearningContent.objects.filter(is_valid=True).count()
    validation_pass_rate = (
        round((valid_content / total_content) * 100, 1) if total_content else 0.0
    )
    avg_gen_time = LearningContent.objects.aggregate(avg=Avg("generation_time_ms"))["avg"] or 0.0

    results_data = {}
    results_path = Path(settings.RESULTS_JSON_PATH)
    if results_path.exists():
        try:
            results_data = json.loads(results_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            results_data = {}

    return render(
        request,
        "dashboard/admin_dashboard.html",
        {
            "total_users": total_users,
            "learner_count": learner_count,
            "teacher_count": teacher_count,
            "admin_count": admin_count,
            "kb_count": KnowledgeBase.objects.count(),
            "question_count": Question.objects.count(),
            "assessment_count": Assessment.objects.count(),
            "total_content": total_content,
            "pending_content": LearningContent.objects.filter(
                status=LearningContent.STATUS_PENDING
            ).count(),
            "validation_pass_rate": validation_pass_rate,
            "avg_gen_time": round(avg_gen_time, 2),
            "results_data": results_data,
        },
    )


@role_required(User.ROLE_ADMIN)
def admin_users_view(request):
    if request.method == "POST":
        action = request.POST.get("action")
        if action == "toggle_active":
            uid = request.POST.get("user_id")
            target = get_object_or_404(User, pk=uid)
            if target == request.user:
                messages.warning(request, "You cannot deactivate your own admin session.")
            else:
                target.is_active = not target.is_active
                target.save(update_fields=["is_active"])
                messages.success(request, f"Updated active status for {target.email}.")
        elif action == "create_user":
            name = request.POST.get("full_name", "").strip()
            email = request.POST.get("email", "").strip().lower()
            password = request.POST.get("password", "")
            role = request.POST.get("role", User.ROLE_LEARNER)
            extra = request.POST.get("extra", "Python Programming").strip()

            if not name or not email or len(password) < 6:
                messages.error(request, "Provide valid name, email, and password (6+ chars).")
            elif User.objects.filter(email=email).exists():
                messages.error(request, f"Email {email} is already registered.")
            else:
                new_user = User.objects.create_user(
                    username=email,
                    email=email,
                    password=password,
                    role=role,
                    full_name=name,
                    is_staff=(role == User.ROLE_ADMIN),
                )
                if role == User.ROLE_LEARNER:
                    Learner.objects.create(
                        user=new_user, name=name, email=email, subject=extra or "Python Programming"
                    )
                elif role == User.ROLE_TEACHER:
                    Teacher.objects.create(
                        user=new_user, name=name, email=email, department=extra or "CSE"
                    )
                messages.success(request, f"Created {role} account for {email}.")
        return redirect("dashboard:admin_users")

    role_filter = request.GET.get("role", "")
    users_qs = User.objects.all().order_by("-date_joined")
    if role_filter in (User.ROLE_LEARNER, User.ROLE_TEACHER, User.ROLE_ADMIN):
        users_qs = users_qs.filter(role=role_filter)

    return render(
        request,
        "dashboard/admin_users.html",
        {"users_list": users_qs, "role_filter": role_filter},
    )


@role_required(User.ROLE_ADMIN)
def admin_knowledge_base_view(request):
    edit_id = request.GET.get("edit")
    editing_obj = get_object_or_404(KnowledgeBase, pk=edit_id) if edit_id else None

    if request.method == "POST":
        action = request.POST.get("action", "save")
        if action == "delete":
            del_id = request.POST.get("knowledge_id")
            obj = get_object_or_404(KnowledgeBase, pk=del_id)
            concept_name = obj.concept
            obj.delete()
            messages.success(request, f"Deleted concept '{concept_name}'.")
            return redirect("dashboard:admin_knowledge_base")

        target_id = request.POST.get("knowledge_id")
        instance = get_object_or_404(KnowledgeBase, pk=target_id) if target_id else None
        form = KnowledgeBaseForm(request.POST, instance=instance)
        if form.is_valid():
            saved = form.save()
            messages.success(request, f"Saved Knowledge Base entry '{saved.concept}'.")
            return redirect("dashboard:admin_knowledge_base")
    else:
        form = KnowledgeBaseForm(instance=editing_obj)

    entries = KnowledgeBase.objects.select_related("prerequisite").all()
    return render(
        request,
        "dashboard/admin_knowledge_base.html",
        {
            "form": form,
            "editing_obj": editing_obj,
            "entries": entries,
        },
    )
