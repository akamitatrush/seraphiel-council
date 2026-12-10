"""Dev council: Analyst -> PM -> Architect -> Dev -> QA -> Security."""
from __future__ import annotations

from dataclasses import dataclass, field

ROLE_BY_STEP = {
    "brief": "Mary", "prd": "John", "architecture": "Winston",
    "code": "Amelia", "test": "QA", "review": "Red",
    "deploy": "DevOps", "summary": "Sally",
}


@dataclass
class Council:
    name: str
    roles: list
    role_by_step: dict = field(default_factory=dict)

    def role_for(self, step: str) -> str:
        return self.role_by_step.get(step, self.roles[0])


DEV = Council(name="dev", roles=["Mary", "John", "Winston", "Amelia", "Sally", "QA", "Red", "DevOps"],
              role_by_step=ROLE_BY_STEP)
