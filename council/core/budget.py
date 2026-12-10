"""Token / money budget per agent, council and project.

Modelled on LiteLLM: ``max_budget`` is a hard cap, ``soft_budget``
is an alert threshold. Amounts are in BRL by default (``currency``).
No real money moves here; this is a guardrail, not billing.
"""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Budget:
    """A single budget envelope (one agent, council or project)."""

    name: str
    max_budget: float  # hard cap, e.g. 5.00 BRL
    soft_budget: float = 0.0  # alert at this spend; 0 = 80% of max
    spent: float = 0.0
    tokens_used: int = 0
    currency: str = "BRL"

    def __post_init__(self) -> None:
        if self.max_budget <= 0:
            raise ValueError("max_budget must be > 0")
        if self.soft_budget <= 0:
            self.soft_budget = round(self.max_budget * 0.8, 2)

    @property
    def remaining(self) -> float:
        return round(self.max_budget - self.spent, 2)

    @property
    def soft_alert(self) -> bool:
        """True once spending reaches the soft budget."""
        return self.spent >= self.soft_budget

    @property
    def exceeded(self) -> bool:
        return self.spent >= self.max_budget

    def reserve(self, estimate: float) -> bool:
        """Estimate-then-reject: refuse before running if unaffordable."""
        if estimate < 0:
            raise ValueError("estimate must be >= 0")
        return self.spent + estimate <= self.max_budget

    def spend(self, amount: float, tokens: int = 0) -> None:
        """Record real spend after a call. Raises if it would exceed cap."""
        if amount < 0 or tokens < 0:
            raise ValueError("spend values must be >= 0")
        if self.spent + amount > self.max_budget:
            raise ValueError(
                f"Budget '{self.name}' exceeded: "
                f"{self.spent + amount:.2f} > {self.max_budget:.2f} {self.currency}"
            )
        self.spent = round(self.spent + amount, 2)
        self.tokens_used += tokens

    def as_dict(self) -> dict:
        return {
            "name": self.name, "max_budget": self.max_budget,
            "soft_budget": self.soft_budget, "spent": self.spent,
            "remaining": self.remaining, "tokens_used": self.tokens_used,
            "currency": self.currency, "soft_alert": self.soft_alert,
            "exceeded": self.exceeded,
        }


@dataclass
class BudgetBook:
    """Budgets for a whole run: project -> councils -> agents."""

    project: Budget
    councils: dict = field(default_factory=dict)
    agents: dict = field(default_factory=dict)

    def agent_budget(self, name: str, max_budget: float = 5.0) -> Budget:
        if name not in self.agents:
            self.agents[name] = Budget(name=name, max_budget=max_budget)
        return self.agents[name]
