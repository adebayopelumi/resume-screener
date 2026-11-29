import re
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from data.skills_db import ALIASES, ALL_SKILLS, AMBIGUOUS, CATEGORY_LABELS, SKILLS

# Letters, digits, "+" and "#" count as part of a word, so "c++" and "c#" match
# as whole words while "java" doesn't match inside "javascript".
_LEFT = r"(?<![a-z0-9+#])"
_RIGHT = r"(?![a-z0-9+#])"

# Ambiguous skills are matched case-sensitively and must not touch "&", "-",
# "'" or "." either, which rules out "R&D", "go-to", "Go's" and "J.R".
_AMBIG_LEFT = r"(?<![A-Za-z0-9+#&'.\-])"
_AMBIG_RIGHT = r"(?![A-Za-z0-9+#&'\-])"

# What counts as a skills context around an ambiguous skill:
# "Python, Go", "C/C++/Go", "Languages: R", "in Go", "with R", "Go or Rust".
_CONTEXT_BEFORE = re.compile(
    r"(?:[,/|;:(+&]|\s-|\b(?:and|or|in|with|using|of|including))\s*$", re.IGNORECASE
)
_CONTEXT_AFTER = re.compile(r"\s*(?:[,/|;)]|or\b)")


def _term_regex(term: str) -> str:
    body = re.escape(term)
    if len(term) >= 3 and term[-1].isalpha() and not term.endswith("s"):
        body += "s?"  # plurals: "embeddings", "LLMs", "REST APIs"
    return body


def _build_patterns() -> dict[str, re.Pattern]:
    terms: dict[str, list[str]] = {}
    for skill in ALL_SKILLS:
        if skill not in AMBIGUOUS:
            terms.setdefault(skill, []).append(skill)
    for alias, skill in ALIASES.items():
        terms.setdefault(skill, []).append(alias)
    return {
        skill: re.compile(
            _LEFT + "(?:" + "|".join(_term_regex(t) for t in ts) + ")" + _RIGHT,
            re.IGNORECASE,
        )
        for skill, ts in terms.items()
    }


_PATTERNS = _build_patterns()
_AMBIG_PATTERNS = {
    skill: re.compile(
        _AMBIG_LEFT + "(?:" + "|".join(re.escape(f) for f in rule["forms"]) + ")" + _AMBIG_RIGHT
    )
    for skill, rule in AMBIGUOUS.items()
}


def _ambiguous_found(skill: str, text: str) -> bool:
    for m in _AMBIG_PATTERNS[skill].finditer(text):
        if not AMBIGUOUS[skill]["context"]:
            return True
        before = text[max(0, m.start() - 12):m.start()]
        if _CONTEXT_BEFORE.search(before) or _CONTEXT_AFTER.match(text, m.end()):
            return True
    return False


def extract_skills(text: str) -> dict:
    found: dict[str, list[str]] = {cat: [] for cat in SKILLS}

    for skill in ALL_SKILLS:
        pattern = _PATTERNS.get(skill)
        if (pattern and pattern.search(text)) or (
            skill in AMBIGUOUS and _ambiguous_found(skill, text)
        ):
            found[CATEGORY_LABELS[skill]].append(skill)

    return {k: v for k, v in found.items() if v}


def get_skill_overlap(resume_skills: dict, jd_skills: dict) -> dict:
    resume_flat = {s for skills in resume_skills.values() for s in skills}
    jd_flat = {s for skills in jd_skills.values() for s in skills}

    matched = resume_flat & jd_flat
    missing = jd_flat - resume_flat
    extra = resume_flat - jd_flat

    return {
        "matched": sorted(matched),
        "missing": sorted(missing),
        "extra": sorted(extra),
        "jd_total": len(jd_flat),
        "match_rate": len(matched) / len(jd_flat) if jd_flat else 0.0,
    }
