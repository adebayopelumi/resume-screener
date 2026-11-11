"""Combine semantic similarity and skill match into one match score."""
from src.skill_extractor import get_skill_overlap

DEFAULT_SKILL_WEIGHT = 0.4  # share of the match score that comes from skill match


def match_score(similarity_pct: float, overlap: dict, skill_weight: float) -> float:
    """Blend semantic similarity (0-100) with the skill match rate.

    If the job description names none of the known skills there is nothing to
    match against, so the score is the semantic similarity alone.
    """
    if not overlap["jd_total"]:
        return round(similarity_pct, 1)
    blended = (1 - skill_weight) * similarity_pct + skill_weight * overlap["match_rate"] * 100
    return round(blended, 1)


def rank(resumes: list[dict], jd_skills: dict, skill_weight: float) -> list[dict]:
    """resumes: dicts with "skills" and "similarity" (0-100).

    Returns copies with "overlap" and "score" added, best match first.
    """
    ranked = []
    for r in resumes:
        overlap = get_skill_overlap(r["skills"], jd_skills)
        ranked.append({**r, "overlap": overlap, "score": match_score(r["similarity"], overlap, skill_weight)})
    return sorted(ranked, key=lambda x: (x["score"], x["similarity"]), reverse=True)
