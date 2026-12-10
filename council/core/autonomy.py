"""Autonomy levels L0-L4 (Google SRE model). Default is L1.

The biggest jump is L2 -> L3: that is when the AI starts acting
without asking first. L3 is only allowed for safe tasks with a
token/cost limit, and never for deploy, delete or production changes.
"""
from __future__ import annotations

LEVELS = {
    0: "Manual",
    1: "Assistido",       # AI suggests, human approves and executes (default)
    2: "Parcial",         # AI executes, human approves the plan first
    3: "Alto",            # AI acts alone in well-defined scenarios, human notified
    4: "Total",           # AI solves alone — not recommended to start
}

# Actions that always need a human, whatever the level.
ALWAYS_HUMAN = {"deploy", "delete", "production", "publish", "pay"}

DEFAULT_LEVEL = 1


def level_name(level: int) -> str:
    if level not in LEVELS:
        raise ValueError(f"Unknown autonomy level: {level}")
    return LEVELS[level]


def requires_approval(level: int, action: str) -> bool:
    """True if this action at this level needs a human 'aprovo' first."""
    if level not in LEVELS:
        raise ValueError(f"Unknown autonomy level: {level}")
    if action in ALWAYS_HUMAN:
        return True
    return level <= 1


def can_act_alone(level: int, action: str, safe_task: bool = False) -> bool:
    """L3 may act alone only on safe, well-defined tasks."""
    if action in ALWAYS_HUMAN:
        return False
    if level >= 4:
        return False  # v0.1 never enables L4
    if level == 3:
        return safe_task
    return False
