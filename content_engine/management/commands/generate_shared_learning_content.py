
from django.core.management.base import BaseCommand

from knowledge.models import KnowledgeBase
from content_engine.models import LearningContent
from content_engine.content_generator import AdaptiveContentGenerator
from content_engine.content_requirement import ContentRequirement
from content_engine.content_validator import validate_content


class Command(BaseCommand):
    help = "Generate shared introductory learning content for all concepts."

    def handle(self, *args, **options):
        generator = AdaptiveContentGenerator(force_mode="mode_a")

        requirement = ContentRequirement(
            content_type="introduction",
            difficulty_level="low",
            vocabulary_level="accessible",
            explanation_depth="guided_overview",
            reason="Shared introductory learning content.",
            proficiency=0.0,
            learner_state="not_attempted",
            prerequisite_status="not_checked",
            misconception="",
        )

        concepts = KnowledgeBase.objects.all().order_by(
            "subject", "topic", "concept"
        )

        created = 0
        skipped = 0
        failed = 0

        for concept in concepts:
            if LearningContent.objects.filter(
                learner__isnull=True,
                concept=concept,
            ).exists():
                skipped += 1
                continue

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

                content = LearningContent.objects.create(
                    learner=None,
                    topic=concept.topic,
                    concept=concept,
                    content_type="introduction",
                    difficulty_level="low",
                    explanation=data["explanation"],
                    example=data["example"],
                    practice_questions=data["practice_questions"],
                    summary=data["summary"],
                    remedial_activity=data["remedial_activity"],
                    status=(
                        LearningContent.STATUS_APPROVED
                        if validation["is_valid"]
                        else LearningContent.STATUS_PENDING
                    ),
                    is_valid=validation["is_valid"],
                    validation_issues=validation["issues"],
                    generation_mode=data["generation_mode"],
                )

                created += 1
                self.stdout.write(
                    f"Created: {concept.subject} - {concept.concept} "
                    f"({content.status})"
                )

            except Exception as error:
                failed += 1
                self.stderr.write(
                    f"Failed: {concept.concept} - {error}"
                )

        self.stdout.write(
            self.style.SUCCESS(
                f"Finished. Created: {created}, "
                f"Skipped: {skipped}, Failed: {failed}"
            )
        )
