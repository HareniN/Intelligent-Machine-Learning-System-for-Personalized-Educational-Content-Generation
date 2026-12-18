"""
NLP and Rule-Based Misconception Detection Module.

Uses NLTK tokenization and Porter stemming (fully offline, zero external corpus dependency)
combined with domain rules and prerequisite checks to classify wrong answers into:
- missing_prerequisite
- calculation_error
- concept_confusion
- syntax_or_notation_error
- incomplete_understanding
"""

import re
from typing import Dict, Set

from nltk.stem import PorterStemmer
from nltk.tokenize import RegexpTokenizer

from learner_model.learner_modeling import check_prerequisite_status
from learner_model.models import LearnerModel

_TOKENIZER = RegexpTokenizer(r"[A-Za-z0-9_+\-*/=<>]+")
_STEMMER = PorterStemmer()

_STOPWORDS: Set[str] = {
    "the", "is", "a", "an", "of", "to", "in", "and", "or", "for", "with", "that",
    "this", "it", "be", "as", "by", "on", "at", "from", "are", "was", "were",
}

SYNTAX_MARKERS = {"syntax", "colon", "indent", "bracket", "parenthesis", "quote", "def", "lambda", "=="}


def tokenize_and_stem(text: str) -> Set[str]:
    """Tokenize and stem text using NLTK without requiring internet corpus downloads."""
    tokens = _TOKENIZER.tokenize((text or "").lower())
    return {_STEMMER.stem(tok) for tok in tokens if tok not in _STOPWORDS}


def _extract_numbers(text: str):
    return re.findall(r"-?\d+(?:\.\d+)?", text or "")


def classify_misconception(learner, question, wrong_response: str) -> Dict[str, str]:
    """
    Classify the likely misconception behind an incorrect MCQ or short-answer response.

    Returns:
        {"category": str, "detail": str}
    """
    concept = question.concept
    response_clean = (wrong_response or "").strip()
    correct_clean = (question.correct_answer or "").strip()

    # 1. Check explicit misconception hint map on the question (if present)
    hints = question.misconception_hints or {}
    if response_clean in hints:
        mapped = hints[response_clean]
        return {
            "category": mapped,
            "detail": f"Selected distractor '{response_clean}' indicates {mapped.replace('_', ' ')}.",
        }

    # 2. Check missing prerequisite first if prerequisite concept is weak/missing
    prereq_status, prereq_note = check_prerequisite_status(learner, concept)
    if prereq_status == LearnerModel.PREREQ_MISSING:
        return {
            "category": "missing_prerequisite",
            "detail": prereq_note or f"Prerequisite '{concept.prerequisite.concept}' is not yet mastered.",
        }

    # 3. Numeric proximity / sign / arithmetic slip -> calculation_error
    resp_nums = _extract_numbers(response_clean)
    corr_nums = _extract_numbers(correct_clean)
    if resp_nums and corr_nums:
        try:
            r_val = float(resp_nums[0])
            c_val = float(corr_nums[0])
            if abs(r_val + c_val) < 1e-6 or abs(r_val - c_val) <= max(5.0, abs(c_val) * 0.5):
                return {
                    "category": "calculation_error",
                    "detail": (
                        f"Numeric response ({response_clean}) is close to or sign-inverted "
                        f"from expected ({correct_clean}), indicating an arithmetic/calculation slip."
                    ),
                }
        except ValueError:
            pass

    # 4. Syntax or notation cue in Python/Math short answers
        # 4. Syntax or notation cue in Python/Math short answers
    resp_lower = response_clean.lower()

    syntax_words = {
        "syntax", "colon", "indent", "bracket",
        "parenthesis", "quote", "def", "lambda"
    }

    syntax_symbols = [":", "==", "()", "[]", "{}", "="]

    has_syntax_word = any(
        word in resp_lower.split() for word in syntax_words
    )

    has_syntax_symbol = any(
        symbol in response_clean for symbol in syntax_symbols
    )

    if has_syntax_word or has_syntax_symbol:
        return {
            "category": "syntax_or_notation_error",
            "detail": "The response contains incorrect or incomplete syntax or mathematical notation.",
        }


    # 5. NLTK stemmed token similarity against explanation & sibling concepts -> concept_confusion
    resp_stems = tokenize_and_stem(response_clean)
    corr_stems = tokenize_and_stem(correct_clean)
    expl_stems = tokenize_and_stem(question.explanation)

    overlap_corr = len(resp_stems & corr_stems) / max(1, len(corr_stems))
    overlap_expl = len(resp_stems & expl_stems) / max(1, len(expl_stems))

    if 0.15 <= overlap_corr < 0.65 or overlap_expl >= 0.15:
        return {
            "category": "concept_confusion",
            "detail": (
                f"Response shares partial terminology with '{concept.concept}' "
                "but confuses key distinctions."
            ),
        }

    # 6. Check if learner gave a very short/empty answer -> incomplete_understanding
    if len(resp_stems) <= 1:
        return {
            "category": "incomplete_understanding",
            "detail": f"Brief or unelaborated response on '{concept.concept}'; review core definition and examples.",
        }

    return {
        "category": "concept_confusion",
        "detail": f"Misapplied rule or definition for '{concept.concept}'.",
    }
