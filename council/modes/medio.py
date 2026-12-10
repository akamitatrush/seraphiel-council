"""Medium mode (Spec Kit): spec first, then build."""
from __future__ import annotations

from .leve import Mode

MEDIO = Mode(name="medio", steps=["brief", "prd", "architecture", "code", "test"])
