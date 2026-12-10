"""Trigger levels (Ralph-style): rules that wake an agent up.

Triggers are our rules, not the neural network itself:
``if <event> then <action>``. Escalation: 7 failures in a row, or
2 failures on architecture, escalate to a stronger model + Seraphiel.
"""
from __future__ import annotations

from dataclasses import dataclass, field

MAX_ITERATIONS = 7        # Ralph standard: escalate after 7 tries
MAX_ARCH_FAILURES = 2     # early escalation for architecture / low confidence


@dataclass
class TriggerEngine:
    failures: int = 0
    arch_failures: int = 0
    events: list = field(default_factory=list)

    def evaluate(self, event: str, **context) -> list:
        """Return the actions triggered by one event (Portuguese labels)."""
        self.events.append(event)
        actions = []
        if event == "qa_bug_found":
            actions.append("disparar_dev_corrigir")
        elif event == "cost_over_5":
            actions.append("alertar_custo")
            actions.append("trocar_modelo_barato")
        elif event == "agent_stuck":
            self.failures += 1
            actions.append("disparar_seraphiel_decidir")
        elif event == "arch_failure":
            self.arch_failures += 1
            self.failures += 1
            actions.append("escalar_modelo_forte")
        elif event == "user_approved":
            actions.append("disparar_deploy")
        elif event == "online_failed":
            actions.append("fallback_offline_ollama")
        if self.should_escalate():
            actions.append("escalar_seraphiel")
        return actions

    def should_escalate(self) -> bool:
        return self.failures >= MAX_ITERATIONS or self.arch_failures >= MAX_ARCH_FAILURES

    def reset(self) -> None:
        self.failures = 0
        self.arch_failures = 0
