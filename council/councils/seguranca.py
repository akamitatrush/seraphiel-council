"""Security council: Red Team attacks, Blue Team defends.

Red finds the flaw; Blue fixes it. The chair (Seraphiel) only
accepts the result when Blue's fix answers Red's finding.
"""
from __future__ import annotations

from .dev import Council

ROLE_BY_STEP = {
    "brief": "Red", "prd": "Red", "architecture": "Red",
    "code": "Red", "test": "Red", "review": "Red",
    "deploy": "DevOps", "summary": "Sally",
}

SEGURANCA = Council(
    name="seguranca",
    roles=["Red", "Blue", "QA", "Sally"],
    role_by_step={**ROLE_BY_STEP, "code": "Blue", "test": "Blue"},
)
