"""Light mode (GSD + Ralph): few steps, fast, cheap."""
from __future__ import annotations

from dataclasses import dataclass

@dataclass
class Mode:
    name: str
    steps: list

LEVE = Mode(name="leve", steps=["brief", "code", "test"])
