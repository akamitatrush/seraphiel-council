"""Ollama provider — local, offline LLM (stub in v0.1).

Real behaviour (v0.2, after the user installs Ollama and pulls a
model): POST http://localhost:11434/api/generate with the model name.
v0.1 does NOT call the network; it reports availability so the
fallback chain can be tested without Ollama installed.
"""
from __future__ import annotations

import os

from .base import BaseProvider, ProviderResult

DEFAULT_MODEL = "llama-3.3"
OLLAMA_HOST = os.environ.get("OLLAMA_HOST", "http://localhost:11434")


class OllamaProvider(BaseProvider):
    """Local provider. ``available`` is False until Ollama answers."""

    name = "ollama"

    def __init__(self, model: str = DEFAULT_MODEL, host: str = OLLAMA_HOST):
        self.model = model
        self.host = host
        self.available = False  # set True only after a real health check

    def complete(self, prompt: str, model: str = "") -> str:
        if not self.available:
            raise RuntimeError(
                "Ollama indisponível (modo degradado). Instale o Ollama e "
                f"rode: ollama pull {model or self.model}"
            )
        return ""  # replaced by the real HTTP call in v0.2

    def fallback_result(self, prompt: str) -> ProviderResult:
        """Degraded-mode answer used when every online provider fails."""
        return ProviderResult(
            text="[offline:ollama] Modo degradado — online indisponível; "
                 "resposta local simplificada, sem chamada de rede.",
            model=self.model, degraded=True)
