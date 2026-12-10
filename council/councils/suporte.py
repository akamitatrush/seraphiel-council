"""Support council: triage -> diagnosis -> answer with sources -> handoff.

Like Aegis Support: answer only with cited sources; say "não sei"
when the answer is not in the base — never invent.
"""
from __future__ import annotations

from .dev import Council

ROLE_BY_STEP = {
    "brief": "Mary", "prd": "John", "architecture": "Winston",
    "code": "Amelia", "test": "QA", "review": "Red",
    "deploy": "DevOps", "summary": "Sally",
}

SUPORTE = Council(name="suporte", roles=["Mary", "John", "Amelia", "QA", "Sally"],
                  role_by_step=ROLE_BY_STEP)
