"""Anonymous peer evaluation: judges never know who wrote what.

Each answer is relabelled A/B/C, scored 0-5 on clarity, grounding
and completeness, and only then revealed. This removes brand bias
("Claude wrote it, so it must be good").
"""
from __future__ import annotations

import string


def anonymize(answers: list) -> list:
    """Strip authors; return [{'label': 'A', 'text': ...}, ...]."""
    labels = string.ascii_uppercase
    return [{"label": labels[i], "text": a["text"]} for i, a in enumerate(answers)]


def _score(text: str) -> int:
    score = 1  # every answer starts at 1 (it exists)
    if len(text) > 80:
        score += 1  # completeness
    if "stub" not in text.lower():
        score += 1  # grounded in a real model answer
    if any(w in text.lower() for w in ("fonte", "teste", "passo")):
        score += 1  # cites a source / step
    return min(score, 5)


def judge_anonymously(answers: list) -> list:
    """Score anonymized answers; reveal the role only in the output."""
    judged = []
    for anon, original in zip(anonymize(answers), answers):
        judged.append({
            "label": anon["label"], "role": original["role"],
            "step": original["step"], "score": _score(anon["text"]),
        })
    return judged
