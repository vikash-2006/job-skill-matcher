# backend/ml/matcher.py
# Skill gap analysis and fit score computation
# ─────────────────────────────────────────────────────────────

from typing import List, Dict, Any


# ── Importance weights ─────────────────────────────────────────
# must_have skills carry more weight in the fit score calculation.
IMPORTANCE_WEIGHT: Dict[str, float] = {
    "must_have":    1.0,
    "good_to_have": 0.6,
    "optional":     0.3,
}


def compute_fit_score(
    user_skill_names: List[str],
    required_skills:  List[Dict[str, Any]],  # [{name, importance}, …]
) -> float:
    """
    Compute a weighted fit score (0.0 – 100.0).

    Score = (sum of weights for skills the user HAS)
            / (sum of weights for ALL required skills)  × 100

    Args:
        user_skill_names: Canonical skill names the user has.
        required_skills:  List of dicts with keys 'name' and 'importance'.

    Returns:
        Float between 0.0 and 100.0 (rounded to 2 decimal places).
    """
    if not required_skills:
        return 0.0

    user_set   = {s.lower() for s in user_skill_names}
    total_weight  = 0.0
    earned_weight = 0.0

    for req in required_skills:
        weight       = IMPORTANCE_WEIGHT.get(req["importance"], 0.3)
        total_weight += weight

        if req["name"].lower() in user_set:
            earned_weight += weight

    if total_weight == 0:
        return 0.0

    score = (earned_weight / total_weight) * 100.0
    return round(score, 2)


def get_missing_skills(
    user_skill_names: List[str],
    required_skills:  List[Dict[str, Any]],
) -> List[Dict[str, Any]]:
    """
    Return the list of required skills that the user does NOT have.

    Args:
        user_skill_names: Canonical skill names the user has.
        required_skills:  List of dicts with keys 'id', 'name', 'importance'.

    Returns:
        Filtered list of required skills (same dict structure) sorted by
        importance (must_have first, then good_to_have, then optional).
    """
    user_set = {s.lower() for s in user_skill_names}
    order    = {"must_have": 0, "good_to_have": 1, "optional": 2}

    missing = [
        req for req in required_skills
        if req["name"].lower() not in user_set
    ]

    missing.sort(key=lambda r: order.get(r["importance"], 3))
    return missing


def get_matched_skills(
    user_skill_names: List[str],
    required_skills:  List[Dict[str, Any]],
) -> List[str]:
    """
    Return skill names the user already has that match the role.
    """
    required_set = {r["name"].lower() for r in required_skills}
    return [s for s in user_skill_names if s.lower() in required_set]
