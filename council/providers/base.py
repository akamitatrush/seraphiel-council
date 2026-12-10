"""Provider interface + model registry.

A provider is one LLM backend. Adding a model means adding one row
to ``MODELS`` (name + key env var, or "local") — no code change.
v0.1 ships stubs only: no real network call, no real key.
"""
from __future__ import annotations

from dataclasses import dataclass

# name -> (vendor, kind, env var with the key, or "local")
MODELS = {
    # --- Online, commercial ---
    "gpt-5": ("OpenAI", "online", "OPENAI_API_KEY"),
    "gpt-4o": ("OpenAI", "online", "OPENAI_API_KEY"),
    "claude-opus": ("Anthropic", "online", "ANTHROPIC_API_KEY"),
    "claude-sonnet": ("Anthropic", "online", "ANTHROPIC_API_KEY"),
    "claude-haiku": ("Anthropic", "online", "ANTHROPIC_API_KEY"),
    "gemini-2.5-pro": ("Google", "online", "GEMINI_API_KEY"),
    "gemini-2.5-flash": ("Google", "online", "GEMINI_API_KEY"),
    "grok-4": ("xAI", "online", "XAI_API_KEY"),
    "deepseek-v3": ("DeepSeek", "online", "DEEPSEEK_API_KEY"),
    "deepseek-r1": ("DeepSeek", "online", "DEEPSEEK_API_KEY"),
    "mistral-large": ("Mistral", "online", "MISTRAL_API_KEY"),
    "codestral": ("Mistral", "online", "MISTRAL_API_KEY"),
    "qwen-max": ("Alibaba", "online", "QWEN_API_KEY"),
    "kimi-k2": ("Moonshot", "online", "KIMI_API_KEY"),
    "glm-4.6": ("Zhipu", "online", "ZHIPU_API_KEY"),
    "command-r-plus": ("Cohere", "online", "COHERE_API_KEY"),
    # --- Aggregators (one key, many models) ---
    "openrouter": ("OpenRouter", "aggregator", "OPENROUTER_API_KEY"),
    "litellm": ("LiteLLM", "aggregator", "LITELLM_API_KEY"),
    "together": ("Together AI", "aggregator", "TOGETHER_API_KEY"),
    "fireworks": ("Fireworks", "aggregator", "FIREWORKS_API_KEY"),
    "groq": ("Groq", "aggregator", "GROQ_API_KEY"),
    "cerebras": ("Cerebras", "aggregator", "CEREBRAS_API_KEY"),
    # --- Offline, local (Ollama / LM Studio) ---
    "llama-3.3": ("Meta", "local", "local"),
    "llama-4": ("Meta", "local", "local"),
    "qwen2.5-coder": ("Alibaba", "local", "local"),
    "qwen3": ("Alibaba", "local", "local"),
    "mistral-7b": ("Mistral", "local", "local"),
    "mixtral": ("Mistral", "local", "local"),
    "deepseek-r1-distilled": ("DeepSeek", "local", "local"),
    "gemma-3": ("Google", "local", "local"),
    "phi-4": ("Microsoft", "local", "local"),
    "starcoder2": ("BigCode", "local", "local"),
}


def models_by_kind(kind: str) -> list:
    return sorted(n for n, (_, k, _) in MODELS.items() if k == kind)


@dataclass
class ProviderResult:
    text: str
    model: str
    tokens: int = 0
    degraded: bool = False  # True when served by the offline fallback


class BaseProvider:
    """Interface every provider must implement."""

    name = "base"

    def complete(self, prompt: str, model: str = "") -> str:
        raise NotImplementedError


class StubProvider(BaseProvider):
    """Deterministic stand-in for tests and for running without a key.

    It never calls a network and never invents a fact: it echoes the
    step back and says it is a stub, so a v0.1 answer is never
    mistaken for a real model answer.
    """

    name = "stub"

    def complete(self, prompt: str, model: str = "stub") -> str:
        role = prompt.split("]")[0].lstrip("[") if "]" in prompt else "agente"
        return (
            f"[stub:{role}] Resposta simulada (sem chamada real de LLM). "
            f"Conecte um provedor real com chave em variável de ambiente "
            f"para receber a resposta do modelo."
        )
