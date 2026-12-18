"""
Evaluation Script for Intelligent Machine Learning System for Personalized Educational Content Generation.

Computes and reports:
1. Learner-state classification accuracy, precision, recall, F1, and confusion matrix
   (Random Forest vs Decision Tree comparison).
2. Content validation pass rate and average content generation time (ms).
3. Saves all computed metrics to results.json and renders confusion_matrix.png.
"""

import json
import os
from pathlib import Path
import time

import django
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "iml_system.settings")
django.setup()

from django.conf import settings  # noqa: E402
from accounts.models import Learner  # noqa: E402
from content_engine.content_validator import generate_and_save_validated_content  # noqa: E402
from content_engine.models import LearningContent  # noqa: E402
from knowledge.models import KnowledgeBase  # noqa: E402
from learner_model.ml_models import train_and_evaluate_models  # noqa: E402


def plot_confusion_matrix(cm_list, labels, output_path: Path):
    """Render and save a clean confusion matrix PNG using matplotlib."""
    cm = np.array(cm_list)
    fig, ax = plt.subplots(figsize=(6.5, 5.2))
    im = ax.imshow(cm, interpolation="nearest", cmap=plt.cm.Blues)
    ax.figure.colorbar(im, ax=ax)

    display_labels = [lbl.replace("_", "\n").title() for lbl in labels]
    ax.set(
        xticks=np.arange(len(labels)),
        yticks=np.arange(len(labels)),
        xticklabels=display_labels,
        yticklabels=display_labels,
        ylabel="True Learner State",
        xlabel="Predicted Learner State",
        title="Random Forest Confusion Matrix (Held-Out Test Set)",
    )

    thresh = cm.max() / 2.0 if cm.size else 0
    for i in range(cm.shape[0]):
        for j in range(cm.shape[1]):
            ax.text(
                j,
                i,
                format(cm[i, j], "d"),
                ha="center",
                va="center",
                color="white" if cm[i, j] > thresh else "black",
                fontsize=12,
                fontweight="bold",
            )

    fig.tight_layout()
    fig.savefig(output_path, dpi=150)
    plt.close(fig)


def evaluate_content_pipeline():
    """Benchmark live content generation + validation over sample learner-concept pairs."""
    learners = list(Learner.objects.all()[:5])
    concepts = list(KnowledgeBase.objects.all()[:6])

    durations = []
    valid_count = 0
    total_checked = 0

    for learner in learners:
        for concept in concepts[:2]:
            t0 = time.perf_counter()
            content, validation = generate_and_save_validated_content(learner, concept)
            elapsed_ms = (time.perf_counter() - t0) * 1000.0
            durations.append(content.generation_time_ms or elapsed_ms)
            if validation["is_valid"]:
                valid_count += 1
            total_checked += 1

    # Also compute aggregate metrics across all persisted LearningContent rows
    all_contents = list(LearningContent.objects.all())
    all_valid = sum(1 for c in all_contents if c.is_valid)
    all_total = len(all_contents)

    return {
        "benchmark_samples": total_checked,
        "benchmark_pass_rate": round((valid_count / total_checked) * 100, 2) if total_checked else 0.0,
        "benchmark_avg_generation_time_ms": round(sum(durations) / len(durations), 2) if durations else 0.0,
        "total_stored_content": all_total,
        "overall_validation_pass_rate": round((all_valid / all_total) * 100, 2) if all_total else 0.0,
    }


def main():
    ml_results = train_and_evaluate_models(save_results=False)
    content_metrics = evaluate_content_pipeline()

    combined = {
        **ml_results,
        "content_pipeline": content_metrics,
    }

    results_path = Path(settings.RESULTS_JSON_PATH)
    results_path.write_text(json.dumps(combined, indent=2), encoding="utf-8")

    rf = combined["random_forest"]
    cm_path = Path(settings.CONFUSION_MATRIX_PATH)
    plot_confusion_matrix(rf["confusion_matrix"], rf["labels"], cm_path)

    print("=== Evaluation Summary ===")
    print(f"Random Forest -> Accuracy: {rf['accuracy']:.4f}, Precision: {rf['precision']:.4f}, "
          f"Recall: {rf['recall']:.4f}, F1: {rf['f1']:.4f}")
    print(f"Confusion Matrix:\n{np.array(rf['confusion_matrix'])}")
    dt = combined["decision_tree"]
    print(f"Decision Tree -> Accuracy: {dt['accuracy']:.4f}, F1: {dt['f1']:.4f}")
    print(f"Content Validation Pass Rate: {content_metrics['overall_validation_pass_rate']}% "
          f"(Benchmark Avg Gen Time: {content_metrics['benchmark_avg_generation_time_ms']} ms)")
    print(f"Saved metrics to: {results_path}")
    print(f"Saved confusion matrix PNG to: {cm_path}")


if __name__ == "__main__":
    main()
