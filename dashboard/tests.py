"""
Comprehensive Django Unit & Integration Tests for the Adaptive Personalized Learning System.

Covers:
1. Learner registration
2. Valid login
3. Invalid login rejection
4. Personalized content generation (Mode A & Mode B fallback)
5. Adaptive assessment end-to-end loop
6. Knowledge gap and missing prerequisite detection
7. Content validation failure and 3-attempt regeneration -> pending teacher review
8. Learner progress report page
9. Teacher content approval and rejection (plus role-based access control)
10. Bayesian Knowledge Tracing LearnerModel update
"""

from django.test import TestCase, override_settings
from django.urls import reverse

from accounts.models import Learner, Teacher, User
from assessment.adaptive_assessment import process_assessment_submission
from assessment.models import Assessment, Question
from content_engine.content_generator import BaseContentGenerator
from content_engine.content_validator import generate_and_save_validated_content
from content_engine.models import LearningContent
from knowledge.models import KnowledgeBase
from learner_model.learner_modeling import (
    BayesianKnowledgeTracer,
    get_or_create_learner_model,
    update_learner_model,
)
from learner_model.models import LearnerModel


class BrokenGenerator(BaseContentGenerator):
    """Stub generator returning invalid content to verify 3-retry regeneration & pending status."""

    mode_name = "broken_stub"

    def __init__(self):
        self.calls = 0

    def generate(self, concept, requirement, learner=None):
        self.calls += 1
        return {
            "subject": concept.subject,
            "topic": "Wrong Topic",
            "concept": concept.concept,
            "content_type": requirement.content_type,
            "difficulty_level": requirement.difficulty_level,
            "explanation": "",
            "example": "",
            "practice_questions": [],
            "summary": "",
            "remedial_activity": "",
            "generation_mode": self.mode_name,
        }


class AdaptiveLearningSystemTests(TestCase):
    def setUp(self):
        self.learner_user = User.objects.create_user(
            username="student@example.com",
            email="student@example.com",
            password="Password123!",
            role=User.ROLE_LEARNER,
            full_name="Test Learner",
        )
        self.learner = Learner.objects.create(
            user=self.learner_user,
            name="Test Learner",
            email="student@example.com",
            subject="Python Programming",
            grade_level="Undergraduate - Year 2",
        )

        self.teacher_user = User.objects.create_user(
            username="teacher@example.com",
            email="teacher@example.com",
            password="Password123!",
            role=User.ROLE_TEACHER,
            full_name="Test Teacher",
        )
        self.teacher = Teacher.objects.create(
            user=self.teacher_user,
            name="Test Teacher",
            email="teacher@example.com",
            department="CSE",
            role="Assistant Professor",
        )

        self.prereq_concept = KnowledgeBase.objects.create(
            subject="Python Programming",
            topic="Python Basics",
            concept="Variables and Data Types",
            prerequisite=None,
            learning_objective="Understand int, float, str, and bool.",
                        base_explanation="Variables store references to values of specific data types.",
            worked_example="x = 10\nname = 'SEC'",
            remedial_activity="Inspect 4 types using type().",
            summary="Python supports dynamic types.",
        )

        self.concept = KnowledgeBase.objects.create(
            subject="Python Programming",
            topic="Python Basics",
            concept="Operators and Expressions",
            prerequisite=self.prereq_concept,
            learning_objective="Evaluate arithmetic and modulo expressions.",
                        base_explanation="Operators like // and % perform floor division and modulo.",
            worked_example="17 // 5 == 3 and 17 % 5 == 2",
            remedial_activity="Trace 3 precedence examples.",
            summary="Operator precedence governs evaluation order.",
        )

        self.q_low = Question.objects.create(
            concept=self.concept,
            difficulty=Question.DIFF_LOW,
            question_type=Question.TYPE_MCQ,
            text="What is 10 // 3 in Python?",
            options=["3", "1", "3.33", "30"],
            correct_answer="3",
            explanation="Floor division // returns integer quotient 3.",
        )
        self.q_med = Question.objects.create(
            concept=self.concept,
            difficulty=Question.DIFF_MEDIUM,
            question_type=Question.TYPE_MCQ,
            text="What is 2 + 3 * 4?",
            options=["14", "20", "24", "9"],
            correct_answer="14",
            explanation="Multiplication executes before addition: 2 + 12 = 14.",
        )
        self.q_high = Question.objects.create(
            concept=self.concept,
            difficulty=Question.DIFF_HIGH,
            question_type=Question.TYPE_MCQ,
            text="What is (2 ** 4) % 5?",
            options=["1", "3", "4", "0"],
            correct_answer="1",
            explanation="16 % 5 = 1.",
        )

    def test_learner_registration(self):
        response = self.client.post(
            reverse("accounts:register"),
            {
                "name": "New Student",
                "email": "newstudent@example.com",
                "subject": "Python Programming",
                "grade_level": "Undergraduate - Year 1",
                "password": "StrongPass99!",
                "confirm_password": "StrongPass99!",
            },
        )
        self.assertEqual(response.status_code, 302)
        user = User.objects.get(email="newstudent@example.com")
        self.assertEqual(user.role, User.ROLE_LEARNER)
        self.assertTrue(user.check_password("StrongPass99!"))
        self.assertNotEqual(user.password, "StrongPass99!")
        self.assertTrue(Learner.objects.filter(email="newstudent@example.com").exists())

    def test_open_teacher_registration_any_email(self):
        response = self.client.post(
            reverse("accounts:register"),
            {
                "role": User.ROLE_TEACHER,
                "name": "External Instructor",
                "email": "instructor@gmail.com",
                "department": "Computer Science",
                "password": "StrongPass99!",
                "confirm_password": "StrongPass99!",
            },
        )
        self.assertEqual(response.status_code, 302)
        user = User.objects.get(email="instructor@gmail.com")
        self.assertEqual(user.role, User.ROLE_TEACHER)
        self.assertTrue(Teacher.objects.filter(email="instructor@gmail.com").exists())

    def test_valid_login(self):
        response = self.client.post(
            reverse("accounts:login"),
            {"email": "student@example.com", "password": "Password123!"},
        )
        self.assertRedirects(response, reverse("dashboard:home"), fetch_redirect_response=False)

    def test_invalid_login(self):
        response = self.client.post(
            reverse("accounts:login"),
            {"email": "student@example.com", "password": "WrongPassword!"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Invalid email or password")

    @override_settings(LLM_API_KEY="")
    def test_content_generation_offline_mode_a(self):
        content, validation = generate_and_save_validated_content(self.learner, self.concept)
        self.assertTrue(validation["is_valid"])
        self.assertEqual(content.generation_mode, "mode_a_template")
        self.assertEqual(content.status, LearningContent.STATUS_APPROVED)
        self.assertTrue(len(content.practice_questions) >= 1)

    def test_learner_model_bkt_update(self):
        tracer = BayesianKnowledgeTracer()
        p_after_correct = tracer.update(0.25, True)
        p_after_wrong = tracer.update(0.25, False)
        self.assertGreater(p_after_correct, 0.25)
        self.assertLess(p_after_wrong, p_after_correct)

        lm = update_learner_model(self.learner, self.prereq_concept, is_correct=True, time_taken=12.0)
        self.assertGreater(lm.proficiency, 0.25)
        self.assertEqual(lm.attempts_count, 1)
        self.assertEqual(lm.correct_count, 1)

    def test_knowledge_gap_and_missing_prerequisite_detection(self):
        # Prerequisite is weak (< 0.50), so dependent concept must flag missing prerequisite & knowledge_gap
        update_learner_model(self.learner, self.prereq_concept, is_correct=False, time_taken=30.0)
        lm = get_or_create_learner_model(self.learner, self.concept)
        self.assertEqual(lm.prerequisite_status, LearnerModel.PREREQ_MISSING)
        self.assertTrue(lm.knowledge_gap)

    def test_adaptive_assessment_wrong_vs_correct(self):
        # Master prerequisite first
        for _ in range(4):
            update_learner_model(self.learner, self.prereq_concept, is_correct=True, time_taken=8.0)

        # Wrong answer yields score=0, misconception detection, and remedial content
        wrong_res = process_assessment_submission(
            learner=self.learner,
            question=self.q_low,
            response="1",
            time_taken=22.0,
        )
        self.assertFalse(wrong_res["is_correct"])
        self.assertEqual(wrong_res["score"], 0.0)
        self.assertNotEqual(wrong_res["misconception"]["category"], "")
        self.assertEqual(wrong_res["adapted_content"].content_type, "remediation")
        self.assertEqual(Assessment.objects.filter(learner=self.learner).count(), 1)

        # Repeated correct answers raise proficiency and shift content away from remediation
        for q in [self.q_low, self.q_med, self.q_high, self.q_high]:
            res = process_assessment_submission(
                learner=self.learner,
                question=q,
                response=q.correct_answer,
                time_taken=9.0,
            )
        self.assertTrue(res["is_correct"])
        self.assertGreaterEqual(res["learner_model"].proficiency, 0.80)
        self.assertIn(
            res["adapted_content"].content_type,
            ("advanced_practice", "assessment_preparation", "revision"),
        )

    def test_validation_failure_regenerates_3_times_and_marks_pending(self):
        broken = BrokenGenerator()
        saved, validation = generate_and_save_validated_content(
            self.learner, self.concept, generator=broken, max_retries=3
        )
        self.assertEqual(broken.calls, 3)
        self.assertFalse(validation["is_valid"])
        self.assertFalse(saved.is_valid)
        self.assertEqual(saved.status, LearningContent.STATUS_PENDING)
        self.assertTrue(len(saved.validation_issues) >= 1)

    def test_progress_report_page(self):
        update_learner_model(self.learner, self.prereq_concept, is_correct=True, time_taken=11.0)
        self.client.login(email="student@example.com", password="Password123!")
        response = self.client.get(reverse("dashboard:progress_report"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Variables and Data Types")

    def test_teacher_approve_and_reject_and_role_protection(self):
        content, _ = generate_and_save_validated_content(self.learner, self.concept)
        content.status = LearningContent.STATUS_PENDING
        content.save()

        # Learner must not access teacher content review
        self.client.login(email="student@example.com", password="Password123!")
        forbidden = self.client.get(reverse("dashboard:teacher_content_review"))
        self.assertEqual(forbidden.status_code, 403)
        self.client.logout()

        # Teacher approves with feedback
        self.client.login(email="teacher@example.com", password="Password123!")
        resp_approve = self.client.post(
            reverse("dashboard:teacher_content_review"),
            {
                "content_id": content.content_id,
                "decision": "approve",
                "teacher_feedback": "Well aligned with syllabus.",
            },
        )
        self.assertEqual(resp_approve.status_code, 302)
        content.refresh_from_db()
        self.assertEqual(content.status, LearningContent.STATUS_APPROVED)
        self.assertEqual(content.teacher_feedback, "Well aligned with syllabus.")

        # Teacher rejects with feedback
        resp_reject = self.client.post(
            reverse("dashboard:teacher_content_review"),
            {
                "content_id": content.content_id,
                "decision": "reject",
                "teacher_feedback": "Add another worked example.",
            },
        )
        self.assertEqual(resp_reject.status_code, 302)
        content.refresh_from_db()
        self.assertEqual(content.status, LearningContent.STATUS_REJECTED)
        self.assertEqual(content.teacher_feedback, "Add another worked example.")


