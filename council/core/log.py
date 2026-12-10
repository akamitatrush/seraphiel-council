"""JSON audit log: who said what, which model, how much it cost.

Every run is recorded so the user can audit it later. Never log
API keys, tokens, passwords or personal data — only metadata.
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from datetime import datetime, timezone

FORBIDDEN_KEYS = {"api_key", "token", "password", "secret", "cpf", "cnpj"}


def _scrub(data: dict) -> dict:
    return {k: v for k, v in data.items() if k.lower() not in FORBIDDEN_KEYS}


@dataclass
class AuditLog:
    run_id: str
    entries: list = field(default_factory=list)

    def record(self, event: str, **data) -> dict:
        entry = {
            "run_id": self.run_id,
            "ts": datetime.now(timezone.utc).isoformat(),
            "event": event,
            **_scrub(data),
        }
        self.entries.append(entry)
        return entry

    def to_json(self) -> str:
        return json.dumps({"run_id": self.run_id, "entries": self.entries},
                          ensure_ascii=False, indent=2)
