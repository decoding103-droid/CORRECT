
import re

# Standard capitalization for common technical terms
TECH_TERMS = {
    "python": "Python",
    "javascript": "JavaScript",
    "html": "HTML",
    "css": "CSS",
    "github": "GitHub",
    "vscode": "VS Code",
    "vs code": "VS Code",
    "mysql": "MySQL",
    "mongodb": "MongoDB",
    "api": "API",
    "apis": "APIs",
    "ai": "AI",
    "ml": "ML",
}


def preserve_technical_terms(original, corrected):
    """Preserve standard capitalization of technical terms."""

    for term, standard in TECH_TERMS.items():
        if re.search(re.escape(term), original, re.IGNORECASE):
            corrected = re.sub(
                re.escape(term),
                lambda match: standard,
                corrected,
                flags=re.IGNORECASE
            )

    return corrected


def protect_question_intent(original, corrected):
    """Prevent a common embedded question from becoming a statement."""

    original_has_question_intent = re.search(
        r"\bask\b.*\bcan\s+we\b",
        original,
        re.IGNORECASE
    )

    if original_has_question_intent:
        corrected = re.sub(
            r"\bask\s+(?:you\s+)?(?:that\s+)?we\s+can\b",
            "ask if we can",
            corrected,
            flags=re.IGNORECASE
        )

    # If the original is explicitly a question, don't silently
    # accept an output that removes its question mark.
    if original.rstrip().endswith("?") and not corrected.rstrip().endswith("?"):
        return None

    return corrected


def validate_correction(original, stage1_text, model_output):
    """Validate model output before displaying it."""

    if not isinstance(model_output, str) or not model_output.strip():
        return stage1_text

    corrected = model_output.strip()

    # Reject obvious malformed output
    if corrected.lower() in {"none", "null", "error"}:
        return stage1_text

    # Protect question meaning
    corrected = protect_question_intent(original, corrected)

    if corrected is None:
        return stage1_text

    # Preserve technical terminology
    corrected = preserve_technical_terms(original, corrected)

    return corrected
