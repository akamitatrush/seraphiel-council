"""Complete mode (BMAD-like whole company): full pipeline + review."""
from __future__ import annotations

from .leve import Mode

COMPLETO = Mode(name="completo",
                steps=["brief", "prd", "architecture", "code", "test", "review", "deploy"])
