"""Provider registry + fallback chain.

Modes: "online-first" (default), "local-first", "local-only".
Fallback: online providers in order, then Ollama local. If every
online provider fails, the run continues in degraded mode — it
never just stops.
"""
from __future__ import annotations

from .base import StubProvider
from .litellm_stub import LiteLLMStub
from .ollama import OllamaProvider

MODES = ("online-first", "local-first", "local-only")


def fallback_chain(mode: str = "online-first") -> list:
    """Ordered provider names for a mode. Raises on unknown mode."""
    if mode not in MODES:
        raise ValueError(f"Unknown fallback mode: {mode}. Use {MODES}")
    online = [LiteLLMStub(), StubProvider()]
    local = [OllamaProvider()]
    if mode == "online-first":
        return online + local
    if mode == "local-first":
        return local + online
    return local  # local-only: nothing leaves the machine
