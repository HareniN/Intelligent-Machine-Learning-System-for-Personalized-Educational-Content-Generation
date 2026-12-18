
from django.core.management.base import BaseCommand

from knowledge.models import KnowledgeBase
from content_engine.models import LearningContent
from content_engine.content_generator import AdaptiveContentGenerator
from content_engine.content_requirement import ContentRequirement
from content_engine.content_validator import validate_content


TARGET_SUBJECTS = [
    "Artificial Intelligence",
    "Computer Networks",
    "Data Structures",
    "Database Management Systems",
    "Java Programming",
    "Machine Learning",
    "Operating Systems",
]


class Command(BaseCommand):
    help = "Safely refresh shared content for the 84 improved concepts."

    def add_arguments(self, parser):
        parser.add_argument(
            "--dry-run",
            action="store_true",
            help="Generate and validate content without saving database records.",
        )

    def handle(self, *args, **options):
        dry_run = options["dry_run"]

        generator = AdaptiveContentGenerator(force_mode="mode_a")

        requirement = ContentRequirement(
            content_type="introduction",
            difficulty_level="low",
            vocabulary_level="accessible",
            explanation_depth="guided_overview",
            reason="Refreshed shared content using improved Knowledge Base material.",
            proficiency=0.0,
            learner_state="not_attempted",
            prerequisite_status="not_checked",
            misconception="",
        )

        concepts = KnowledgeBase.objects.filter(
            subject__in=TARGET_SUBJECTS
        ).order_by("subject", "topic", "concept")

        created = 0
        valid = 0
        pending = 0
        failed = 0

        self.stdout.write(
            f"Found {concepts.count()} concepts."
        )

        if dry_run:
            self.stdout.write(
                self.style.WARNING("DRY RUN: No database records will be saved.")
            )

        for concept in concepts:
            try:
                data = generator.generate(
                    concept,
                    requirement,
                    learner=None,
                )

                validation = validate_content(
                    data,
                    target_concept=concept,
                    target_difficulty="low",
                )

                status = (
                    LearningContent.STATUS_APPROVED
                    if validation["is_valid"]
                    else LearningContent.STATUS_PENDING
                )

                if validation["is_valid"]:
                    valid += 1
                else:
                    pending += 1

                if not dry_run:
                    LearningContent.objects.create(
                        learner=None,
                        topic=concept.topic,
                        concept=concept,
                        content_type="introduction",
                        difficulty_level="low",
                        explanation=data.get("explanation", ""),
                        example=data.get("example", ""),
                        practice_questions=data.get("practice_questions", []),
                        summary=data.get("summary", ""),
                        remedial_activity=data.get("remedial_activity", ""),
                        status=status,
                        is_valid=validation["is_valid"],
                        validation_issues=validation["issues"],
                        generation_mode=data.get(
                            "generation_mode", "mode_a_template"
                        ),
                    )

                created += 1

                self.stdout.write(
                    f"{'Preview' if dry_run else 'Created'}: "
                    f"{concept.subject} - {concept.concept} ({status})"
                )

            except Exception as error:
                failed += 1
                self.stderr.write(
                    f"Failed: {concept.concept} - {error}"
                )

        self.stdout.write(
            self.style.SUCCESS(
                f"Finished. {'Previewed' if dry_run else 'Created'}: {created}, "
                f"Valid: {valid}, Pending: {pending}, Failed: {failed}"
            )
        )
