
from django.test import TestCase
from unittest.mock import patch

from assessment.models import Question, Assessment
from assessment.adaptive_assessment import (
    evaluate_response,
    select_next_question,
    target_difficulty_for_learner,
    process_assessment_submission,
)
from accounts.models import User, Learner
from knowledge.models import KnowledgeBase
from learner_model.models import LearnerModel


class AdaptiveAssessmentTests(TestCase):

    def test_mcq_correct_answer(self):
        question = Question(
            question_type=Question.TYPE_MCQ,
            correct_answer="Python",
        )
        self.assertTrue(evaluate_response(question, "Python"))

    def test_mcq_case_insensitive(self):
        question = Question(
            question_type=Question.TYPE_MCQ,
            correct_answer="Python",
        )
        self.assertTrue(evaluate_response(question, "python"))

    def test_mcq_wrong_answer(self):
        question = Question(
            question_type=Question.TYPE_MCQ,
            correct_answer="Python",
        )
        self.assertFalse(evaluate_response(question, "Java"))

    def test_short_answer_correct(self):
        question = Question(
            question_type=Question.TYPE_SHORT,
            correct_answer="flip",
        )
        self.assertTrue(evaluate_response(question, "flip"))

    def test_empty_answer(self):
        question = Question(
            question_type=Question.TYPE_MCQ,
            correct_answer="Python",
        )
        self.assertFalse(evaluate_response(question, ""))


class AdaptiveDifficultyTests(TestCase):

    def setUp(self):
        user = User.objects.create_user(
            username="testlearner",
            email="test@example.com",
            password="TestPass123!"
        )

        self.learner = Learner.objects.create(
            user=user,
            name="Test Learner",
            email="test@example.com",
            subject="Python Programming"
        )

        self.concept = KnowledgeBase.objects.create(
            subject="Python Programming",
            topic="Python Basics",
            concept="Test Python Concept",
            learning_objective="Understand Python basics"
        )

    def test_new_learner_gets_low_difficulty(self):
        difficulty = target_difficulty_for_learner(
            self.learner, self.concept
        )
        self.assertEqual(difficulty, Question.DIFF_LOW)

    def test_partial_learner_gets_medium_difficulty(self):
        LearnerModel.objects.create(
            learner=self.learner,
            concept=self.concept,
            proficiency=0.65,
            attempts_count=2,
            correct_count=1,
        )

        difficulty = target_difficulty_for_learner(
            self.learner, self.concept
        )
        self.assertEqual(difficulty, Question.DIFF_MEDIUM)

    def test_mastered_learner_gets_high_difficulty(self):
        LearnerModel.objects.create(
            learner=self.learner,
            concept=self.concept,
            proficiency=0.90,
            attempts_count=5,
            correct_count=5,
        )

        difficulty = target_difficulty_for_learner(
            self.learner, self.concept
        )
        self.assertEqual(difficulty, Question.DIFF_HIGH)

    def test_incorrect_answer_reduces_difficulty(self):
        LearnerModel.objects.create(
            learner=self.learner,
            concept=self.concept,
            proficiency=0.90,
            attempts_count=5,
            correct_count=5,
        )

        difficulty = target_difficulty_for_learner(
            self.learner,
            self.concept,
            last_is_correct=False
        )
        self.assertEqual(difficulty, Question.DIFF_MEDIUM)

    def test_select_next_question_for_new_learner(self):
        question = Question.objects.create(
            concept=self.concept,
            difficulty=Question.DIFF_LOW,
            question_type=Question.TYPE_MCQ,
            text="What is Python?",
            options=["Language", "Database", "OS", "Browser"],
            correct_answer="Language",
            explanation="Python is a programming language."
        )

        selected = select_next_question(
            self.learner, self.concept
        )
        self.assertEqual(selected, question)

    def test_select_next_question_excludes_answered_question(self):
        first = Question.objects.create(
            concept=self.concept,
            difficulty=Question.DIFF_LOW,
            question_type=Question.TYPE_MCQ,
            text="Question 1?",
            options=["A", "B", "C", "D"],
            correct_answer="A",
            explanation="Test explanation"
        )

        second = Question.objects.create(
            concept=self.concept,
            difficulty=Question.DIFF_LOW,
            question_type=Question.TYPE_MCQ,
            text="Question 2?",
            options=["A", "B", "C", "D"],
            correct_answer="B",
            explanation="Test explanation"
        )

        selected = select_next_question(
            self.learner,
            self.concept,
            exclude_question_ids=[first.question_id]
        )

        self.assertEqual(selected, second)

    def test_returns_none_when_no_questions_exist(self):
        selected = select_next_question(
            self.learner,
            self.concept
        )
        self.assertIsNone(selected)

    @patch("assessment.adaptive_assessment.generate_and_save_validated_content")
    def test_correct_submission_updates_assessment(self, mock_content):
        mock_content.return_value = (
            "Test adapted content",
            {"valid": True}
        )

        question = Question.objects.create(
            concept=self.concept,
            difficulty=Question.DIFF_LOW,
            question_type=Question.TYPE_MCQ,
            text="What is Python?",
            options=["Language", "Database", "OS", "Browser"],
            correct_answer="Language",
            explanation="Python is a programming language."
        )

        result = process_assessment_submission(
            learner=self.learner,
            question=question,
            response="Language"
        )

        self.assertTrue(result["is_correct"])
        self.assertEqual(result["score"], 100.0)
        self.assertEqual(Assessment.objects.count(), 1)
        self.assertTrue(Assessment.objects.first().is_correct)
        self.assertIsNotNone(result["learner_model"])
        mock_content.assert_called_once()
