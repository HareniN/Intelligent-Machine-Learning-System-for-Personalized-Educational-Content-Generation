"""
Machine Learning Pipeline for Learner State Prediction, Clustering, and Score Regression.

Trains and persists:
1. RandomForestClassifier vs DecisionTreeClassifier for learner state prediction
   from [accuracy, avg_response_time, attempts, hint_requests].
2. KMeans clustering to group learners by overall knowledge level.
3. RandomForestRegressor to predict the learner's next assessment score (0-100).
"""

import json
from pathlib import Path
from typing import Any, Dict, List, Optional

import joblib
import numpy as np
import pandas as pd
from django.conf import settings
from sklearn.cluster import KMeans
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    f1_score,
    mean_absolute_error,
    mean_squared_error,
    precision_score,
    r2_score,
    recall_score,
)
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

from .models import LearnerModel

FEATURE_COLUMNS = ["accuracy", "avg_response_time", "attempts", "hint_requests"]
STATE_LABELS = [
    LearnerModel.STATE_GAP,
    LearnerModel.STATE_PARTIAL,
    LearnerModel.STATE_MASTERED,
]


def _artifacts_dir() -> Path:
    path = Path(settings.ML_ARTIFACTS_DIR)
    path.mkdir(parents=True, exist_ok=True)
    return path


def build_feature_dataframe() -> pd.DataFrame:
    """
    Build a feature DataFrame from LearnerModel and Assessment records in the database.
    Each row represents a (learner, concept) telemetry record.
    """
    from assessment.models import Assessment

    rows: List[Dict[str, Any]] = []
    queryset = LearnerModel.objects.select_related("learner", "concept").filter(
        attempts_count__gt=0
    )

    for lm in queryset:
        assessments = list(
            Assessment.objects.filter(
                learner=lm.learner, question__concept=lm.concept
            ).order_by("created_at")
        )
        if assessments:
            recent_scores = [float(a.score) for a in assessments[-3:]]
            recent_avg = sum(recent_scores) / len(recent_scores)
            last_score = round(0.5 * recent_avg + 0.5 * (lm.proficiency * 100.0), 2)
        else:
            last_score = round(lm.proficiency * 100.0, 2)

        rows.append(
            {
                "learner_id": lm.learner_id,
                "concept_id": lm.concept_id,
                "accuracy": round(lm.accuracy, 4),
                "avg_response_time": round(lm.avg_time_taken, 2),
                "attempts": int(lm.attempts_count),
                "hint_requests": int(lm.hint_requests),
                "proficiency": round(lm.proficiency, 4),
                "learner_state": lm.learner_state,
                "next_score": last_score,
            }
        )

    return pd.DataFrame(rows)


def build_learner_cluster_dataframe() -> pd.DataFrame:
    """Aggregate per-learner metrics for K-Means learner-level clustering."""
    df = build_feature_dataframe()
    if df.empty:
        return pd.DataFrame()

    grouped = (
        df.groupby("learner_id", as_index=False)
        .agg(
            accuracy=("accuracy", "mean"),
            avg_response_time=("avg_response_time", "mean"),
            attempts=("attempts", "mean"),
            hint_requests=("hint_requests", "mean"),
            proficiency=("proficiency", "mean"),
        )
        .reset_index(drop=True)
    )
    return grouped


def _compute_classification_metrics(
    y_true: np.ndarray, y_pred: np.ndarray, labels: List[str]
) -> Dict[str, Any]:
    cm = confusion_matrix(y_true, y_pred, labels=labels)
    return {
        "accuracy": round(float(accuracy_score(y_true, y_pred)), 4),
        "precision": round(
            float(precision_score(y_true, y_pred, average="weighted", zero_division=0)),
            4,
        ),
        "recall": round(
            float(recall_score(y_true, y_pred, average="weighted", zero_division=0)),
            4,
        ),
        "f1": round(
            float(f1_score(y_true, y_pred, average="weighted", zero_division=0)),
            4,
        ),
        "labels": labels,
        "confusion_matrix": cm.tolist(),
    }


def train_and_evaluate_models(save_results: bool = True) -> Dict[str, Any]:
    """
    Train Random Forest, Decision Tree, K-Means, and Score Regressor on DB records.
    Returns computed metrics dictionary and saves artifacts via joblib.
    """
    df = build_feature_dataframe()
    if len(df) < 12:
        raise ValueError(
            "Insufficient training data in database (need at least 12 LearnerModel records with attempts). "
            "Run `python manage.py seed_data` first."
        )

    X = df[FEATURE_COLUMNS].values
    y_class = df["learner_state"].values
    y_reg = df["next_score"].values

    # Stratified split when each class has >= 2 samples
    class_counts = pd.Series(y_class).value_counts()
    stratify_arg = y_class if (class_counts.min() >= 2 and len(df) >= 20) else None

    X_train, X_test, y_train_cls, y_test_cls, y_train_reg, y_test_reg = train_test_split(
        X,
        y_class,
        y_reg,
        test_size=0.25,
        random_state=42,
        stratify=stratify_arg,
    )

    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    # 1. Random Forest Classifier
    rf_clf = RandomForestClassifier(
        n_estimators=120, max_depth=8, random_state=42
    )
    rf_clf.fit(X_train_scaled, y_train_cls)
    rf_preds = rf_clf.predict(X_test_scaled)
    rf_metrics = _compute_classification_metrics(y_test_cls, rf_preds, STATE_LABELS)

    # 2. Decision Tree Classifier (comparison baseline)
    dt_clf = DecisionTreeClassifier(max_depth=5, random_state=42)
    dt_clf.fit(X_train_scaled, y_train_cls)
    dt_preds = dt_clf.predict(X_test_scaled)
    dt_metrics = _compute_classification_metrics(y_test_cls, dt_preds, STATE_LABELS)

    # 3. Regression Model for next score prediction
    score_reg = RandomForestRegressor(n_estimators=100, max_depth=8, random_state=42)
    score_reg.fit(X_train_scaled, y_train_reg)
    reg_preds = score_reg.predict(X_test_scaled)
    rmse = float(np.sqrt(mean_squared_error(y_test_reg, reg_preds)))
    mae = float(mean_absolute_error(y_test_reg, reg_preds))
    r2 = float(r2_score(y_test_reg, reg_preds)) if len(y_test_reg) > 1 else 0.0

    # 4. K-Means clustering on learner-level aggregates
    learner_df = build_learner_cluster_dataframe()
    n_clusters = min(3, len(learner_df)) if len(learner_df) > 0 else 1
    cluster_scaler = StandardScaler()
    X_cluster = cluster_scaler.fit_transform(learner_df[FEATURE_COLUMNS].values)
    kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
    cluster_ids = kmeans.fit_predict(X_cluster)
    learner_df["cluster_id"] = cluster_ids

    # Map cluster IDs to human-readable proficiency tiers sorted by mean proficiency
    cluster_order = (
        learner_df.groupby("cluster_id")["proficiency"]
        .mean()
        .sort_values()
        .index.tolist()
    )
    tier_names = ["Struggling", "Developing", "Proficient"]
    cluster_label_map = {
        int(cid): tier_names[idx] if idx < len(tier_names) else f"Tier {idx + 1}"
        for idx, cid in enumerate(cluster_order)
    }
    learner_df["cluster_label"] = learner_df["cluster_id"].map(cluster_label_map)

    cluster_profiles = {}
    for cid, label in cluster_label_map.items():
        subset = learner_df[learner_df["cluster_id"] == cid]
        cluster_profiles[label] = {
            "count": int(len(subset)),
            "avg_accuracy": round(float(subset["accuracy"].mean()), 4),
            "avg_proficiency": round(float(subset["proficiency"].mean()), 4),
            "avg_response_time": round(float(subset["avg_response_time"].mean()), 2),
        }

    # Persist trained models and scalers with joblib
    artifacts = _artifacts_dir()
    joblib.dump(rf_clf, artifacts / "rf_classifier.joblib")
    joblib.dump(dt_clf, artifacts / "dt_classifier.joblib")
    joblib.dump(score_reg, artifacts / "score_regressor.joblib")
    joblib.dump(scaler, artifacts / "feature_scaler.joblib")
    joblib.dump(
        {
            "kmeans": kmeans,
            "scaler": cluster_scaler,
            "label_map": cluster_label_map,
        },
        artifacts / "kmeans_clusterer.joblib",
    )

    results = {
        "dataset": {
            "total_records": int(len(df)),
            "train_records": int(len(X_train)),
            "test_records": int(len(X_test)),
            "unique_learners": int(len(learner_df)),
            "features": FEATURE_COLUMNS,
        },
        "random_forest": rf_metrics,
        "decision_tree": dt_metrics,
        "regression": {
            "rmse": round(rmse, 4),
            "mae": round(mae, 4),
            "r2": round(r2, 4),
        },
        "kmeans_clustering": {
            "n_clusters": int(n_clusters),
            "inertia": round(float(kmeans.inertia_), 4),
            "clusters": cluster_profiles,
        },
    }

    if save_results:
        results_path = Path(settings.RESULTS_JSON_PATH)
        # Preserve content validation metrics if already computed
        existing = {}
        if results_path.exists():
            try:
                existing = json.loads(results_path.read_text(encoding="utf-8"))
            except json.JSONDecodeError:
                existing = {}
        existing.update(results)
        results_path.write_text(json.dumps(existing, indent=2), encoding="utf-8")

    return results


def _load_artifact(filename: str) -> Optional[Any]:
    path = _artifacts_dir() / filename
    if not path.exists():
        return None
    return joblib.load(path)


def predict_learner_state(
    accuracy: float, avg_response_time: float, attempts: int, hint_requests: int
) -> str:
    """Predict learner state using the saved Random Forest model (with rule fallback)."""
    rf_clf = _load_artifact("rf_classifier.joblib")
    scaler = _load_artifact("feature_scaler.joblib")
    if rf_clf is not None and scaler is not None:
        features = np.array([[accuracy, avg_response_time, attempts, hint_requests]], dtype=float)
        scaled = scaler.transform(features)
        return str(rf_clf.predict(scaled)[0])

    # Fallback heuristic if models are not yet trained
    if accuracy >= 0.80:
        return LearnerModel.STATE_MASTERED
    if accuracy >= 0.50:
        return LearnerModel.STATE_PARTIAL
    return LearnerModel.STATE_GAP


def predict_next_score(
    accuracy: float, avg_response_time: float, attempts: int, hint_requests: int
) -> float:
    """Predict expected next assessment score (0-100) using the saved regressor."""
    reg = _load_artifact("score_regressor.joblib")
    scaler = _load_artifact("feature_scaler.joblib")
    if reg is not None and scaler is not None:
        features = np.array([[accuracy, avg_response_time, attempts, hint_requests]], dtype=float)
        scaled = scaler.transform(features)
        pred = float(reg.predict(scaled)[0])
        return round(max(0.0, min(100.0, pred)), 1)
    return round(max(0.0, min(100.0, accuracy * 100.0)), 1)


def assign_learner_cluster(
    accuracy: float, avg_response_time: float, attempts: int, hint_requests: int
) -> str:
    """Assign a learner to a knowledge-level cluster using saved K-Means model."""
    bundle = _load_artifact("kmeans_clusterer.joblib")
    if bundle is not None:
        features = np.array([[accuracy, avg_response_time, attempts, hint_requests]], dtype=float)
        scaled = bundle["scaler"].transform(features)
        cid = int(bundle["kmeans"].predict(scaled)[0])
        return bundle["label_map"].get(cid, "Developing")
    return "Developing"
