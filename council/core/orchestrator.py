"""Orchestrator: picks mode + council, dispatches agents in order,
collects the Blackboard, runs anonymous judging, and lets Seraphiel
(the chair) synthesize agreements and disagreements.

v0.1 uses the stub provider: no real LLM call, deterministic output
so the flow can be tested end to end without a key.
"""
from __future__ import annotations

import uuid

from .autonomy import DEFAULT_LEVEL, requires_approval
from .blackboard import Blackboard
from .budget import Budget, BudgetBook
from .log import AuditLog
from .triggers import TriggerEngine
from ..councils import get_council
from ..judges.anonymous import judge_anonymously
from ..modes import get_mode
from ..providers.base import StubProvider


class Orchestrator:
    def __init__(self, mode: str = "leve", council_name: str = "dev",
                 autonomy: int = DEFAULT_LEVEL, max_budget: float = 5.0):
        self.mode = get_mode(mode)
        self.council = get_council(council_name)
        self.autonomy = autonomy
        self.budgets = BudgetBook(project=Budget(name="projeto", max_budget=max_budget))
        self.triggers = TriggerEngine()
        self.provider = StubProvider()

    def run(self, question: str, approve: bool = False) -> dict:
        """Run one council session. Returns the synthesis (Portuguese)."""
        run_id = uuid.uuid4().hex[:8]
        log = AuditLog(run_id=run_id)
        board = Blackboard()
        log.record("inicio", pergunta=question, modo=self.mode.name,
                   conselho=self.council.name, autonomia=self.autonomy)
        board.add("Seraphiel", "brief", question)

        answers = []
        for step in self.mode.steps:
            role = self.council.role_for(step)
            budget = self.budgets.agent_budget(role, max_budget=5.0)
            if not budget.reserve(0.10):
                log.record("orcamento_esgotado", agente=role)
                self.triggers.evaluate("cost_over_5")
                break
            text = self.provider.complete(
                prompt=f"[{role}] {question}", model="stub")
            budget.spend(0.10, tokens=len(text) // 4)
            board.add(role, step, text)
            answers.append({"role": role, "step": step, "text": text})
            log.record("resposta_agente", agente=role, etapa=step)
            if board.needs_compaction():
                board.compact()
                log.record("compactacao", motivo="80% da janela")

        judged = judge_anonymously(answers)
        agreements = [j for j in judged if j["score"] >= 3]
        disagreements = [j for j in judged if j["score"] < 3]
        synthesis = (
            f"Síntese do Seraphiel ({self.council.name}, modo {self.mode.name}): "
            f"{len(agreements)} acordo(s), {len(disagreements)} divergência(s). "
            f"Acordos: {', '.join(a['label'] for a in agreements) or 'nenhum'}. "
            f"Divergências: {', '.join(d['label'] for d in disagreements) or 'nenhuma'}."
        )
        board.add("Seraphiel", "decision", synthesis)
        log.record("sintese", sintese=synthesis)
        needs_approval = requires_approval(self.autonomy, "deploy")
        return {
            "run_id": run_id,
            "question": question,
            "mode": self.mode.name,
            "council": self.council.name,
            "answers": answers,
            "judged": judged,
            "synthesis": synthesis,
            "needs_human_approval": needs_approval,
            "approved": approve and not needs_approval,
            "budget": self.budgets.project.as_dict(),
            "log": log.to_json(),
        }
