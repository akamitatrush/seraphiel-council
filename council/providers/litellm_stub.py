"""LiteLLM / OpenRouter gateway stub (v0.1).

Real behaviour (v0.2): route one call to 100+ models through the
LiteLLM gateway, with per-key budgets (``max_budget`` / ``soft_budget``)
and automatic fallback. v0.1 refuses to run without a key in the
environment — keys are never hardcoded, never committed.
"""
from __future__ import annotations

import os

from .base import BaseProvider

KEY_ENV_VARS = ("LITELLM_API_KEY", "OPENROUTER_API_KEY")


class LiteLLMStub(BaseProvider):
    """Gateway stub. Raises until a key is provided via environment."""

    name = "litellm"

    def complete(self, prompt: str, model: str = "") -> str:
        key = next((os.environ.get(v) for v in KEY_ENV_VARS if os.environ.get(v)), None)
        if not key:
            raise RuntimeError(
                "Nenhuma chave de provedor configurada. Defina "
                "LITELLM_API_KEY ou OPENROUTER_API_KEY em variável de "
                "ambiente (nunca no código nem no Git)."
            )
        raise NotImplementedError("LiteLLM gateway real chega na v0.2.")
