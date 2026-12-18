"""
Hybrid Content-Based and Collaborative Filtering Recommender.

- Content-based filtering: matches KnowledgeBase concepts, prerequisite readiness,
  subject preference, and difficulty to the learner's current LearnerModel profile.
- Collaborative filtering: computes cosine similarity across learner proficiency
  vectors to surface concepts where peer learners succeeded.
"""

from typing import Any, Dict, List
import numpy as np

from accounts.models import Learner
from knowledge.models import KnowledgeBase
from learner_model.learner_modeling import check_prerequisite_status
from learner_model.models import LearnerModel


def _cosine_similarity(vec_a: np.ndarray, vec_b: np.ndarray) -> float:
    norm_a = np.linalg.norm(vec_a)
    norm_b = np.linalg.norm(vec_b)
    if norm_a == 0.0 or norm_b == 0.0:
        return 0.0
    return float(np.dot(vec_a, vec_b) / (norm_a * norm_b))


def _collaborative_scores(target_learner: Learner, concepts: List[KnowledgeBase]) -> Dict[int, float]:
    """Estimate peer-success scores per concept using cosine similarity over proficiency vectors."""
    concept_ids = [c.knowledge_id for c in concepts]
    if not concept_ids:
        return {}

    all_learners = list(Learner.objects.all())
    if len(all_learners) < 2:
        return {cid: 0.0 for cid in concept_ids}

    # Build proficiency matrix indexed by learner_id -> vector over concept_ids
    lm_rows = LearnerModel.objects.values_list("learner_id", "concept_id", "proficiency")
    prof_map: Dict[int, Dict[int, float]] = {}
    for lid, cid, prof in lm_rows:
        prof_map.setdefault(lid, {})[cid] = float(prof)

    target_vec = np.array(
        [prof_map.get(target_learner.learner_id, {}).get(cid, 0.25) for cid in concept_ids],
        dtype=float,
    )

    similarities = []
    for other in all_learners:
        if other.learner_id == target_learner.learner_id:
            continue
        other_vec = np.array(
            [prof_map.get(other.learner_id, {}).get(cid, 0.25) for cid in concept_ids],
            dtype=float,
        )
        sim = _cosine_similarity(target_vec, other_vec)
        if sim > 0:
            similarities.append((sim, other.learner_id))

    similarities.sort(key=lambda x: x[0], reverse=True)
    top_peers = similarities[:5]
    if not top_peers:
        return {cid: 0.0 for cid in concept_ids}

    scores: Dict[int, float] = {}
    sim_sum = sum(sim for sim, _ in top_peers) or 1.0
    for cid in concept_ids:
        weighted = sum(
            sim * prof_map.get(peer_id, {}).get(cid, 0.0)
            for sim, peer_id in top_peers
        )
        scores[cid] = round(weighted / sim_sum, 4)
    return scores


def recommend_topics_for_learner(
    learner: Learner, limit: int = 5, subject: str = ""
) -> List[Dict[str, Any]]:
    """
    Recommend top concepts/topics using hybrid content-based + collaborative filtering.
    """
    concepts_qs = KnowledgeBase.objects.select_related("prerequisite").all()
    if subject:
        concepts_qs = concepts_qs.filter(subject=subject)
    concepts = list(concepts_qs)
    if not concepts:
        return []

    lm_by_concept = {
        lm.concept_id: lm
        for lm in LearnerModel.objects.filter(learner=learner).select_related("concept")
    }
    collab_scores = _collaborative_scores(learner, concepts)

    recommendations: List[Dict[str, Any]] = []
    for concept in concepts:
        lm = lm_by_concept.get(concept.knowledge_id)
        prof = lm.proficiency if lm else 0.25
        prereq_status, _ = check_prerequisite_status(learner, concept)

        # Content-based score: prioritize subject match, unmastered gaps, and met prerequisites
        cb_score = 0.0
        if concept.subject == learner.subject:
            cb_score += 0.35

        if lm and lm.knowledge_gap:
            cb_score += 0.40
            reason = "Knowledge Gap Remediation"
        elif lm is None:
            cb_score += 0.30
            reason = "New Concept Introduction"
        elif prof < 0.80:
            cb_score += 0.25
            reason = "Skill Reinforcement"
        else:
            cb_score += 0.05
            reason = "Revision & Advanced Practice"

        if prereq_status == LearnerModel.PREREQ_MET:
            cb_score += 0.20
        elif prereq_status == LearnerModel.PREREQ_MISSING:
            cb_score -= 0.25
            reason = f"Review Prerequisite First ({concept.prerequisite.concept})"

        cf_score = collab_scores.get(concept.knowledge_id, 0.0)
        hybrid_score = round(0.70 * cb_score + 0.30 * cf_score, 4)

        target_difficulty = "low" if prof < 0.5 else ("medium" if prof < 0.8 else "high")
        recommendations.append(
            {
                "concept": concept,
                "knowledge_id": concept.knowledge_id,
                "subject": concept.subject,
                "topic": concept.topic,
                "concept_name": concept.concept,
                "proficiency": round(prof * 100, 1),
                "target_difficulty": target_difficulty,
                "prerequisite_status": prereq_status,
                "content_based_score": round(cb_score, 4),
                "collaborative_score": cf_score,
                "hybrid_score": hybrid_score,
                "reason": reason,
            }
        )

    recommendations.sort(key=lambda item: item["hybrid_score"], reverse=True)
    return recommendations[:limit]
