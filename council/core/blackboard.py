"""Shared Blackboard: every agent reads/writes here, never directly
to another agent. When an agent's context reaches 80% of its window,
it compacts alone and only a summary returns to the Blackboard.
"""
from __future__ import annotations

from dataclasses import dataclass, field

COMPACTION_THRESHOLD = 0.8  # compact at 80% of the context window


@dataclass
class Entry:
    author: str
    kind: str  # brief | prd | architecture | code | test | review | summary | decision
    text: str
    tokens: int = 0

    def __post_init__(self) -> None:
        if self.tokens <= 0:
            # Rough estimate: ~4 chars per token (Portuguese/English text).
            self.tokens = max(1, len(self.text) // 4)


@dataclass
class Blackboard:
    """Append-only shared context for one council run."""

    entries: list = field(default_factory=list)
    max_tokens: int = 128_000

    def add(self, author: str, kind: str, text: str) -> Entry:
        entry = Entry(author=author, kind=kind, text=text)
        self.entries.append(entry)
        return entry

    @property
    def tokens_used(self) -> int:
        return sum(e.tokens for e in self.entries)

    @property
    def usage_ratio(self) -> float:
        return self.tokens_used / self.max_tokens if self.max_tokens else 0.0

    def needs_compaction(self) -> bool:
        return self.usage_ratio >= COMPACTION_THRESHOLD

    def compact(self) -> Entry:
        """Replace old entries with one summary entry (keeps the last)."""
        if len(self.entries) <= 1:
            return self.entries[0] if self.entries else self.add(
                "Seraphiel", "summary", "Resumo: nenhuma decisão ainda.")
        kept = self.entries[-1]
        authors = sorted({e.author for e in self.entries[:-1]})
        kinds = sorted({e.kind for e in self.entries[:-1]})
        summary = (
            f"Resumo compactado de {len(self.entries) - 1} entradas "
            f"({', '.join(kinds)}) por {', '.join(authors)}. "
            f"Última decisão preservada: [{kept.kind}] {kept.text[:200]}"
        )
        self.entries = [Entry(author="Seraphiel", kind="summary", text=summary), kept]
        return self.entries[0]

    def decisions(self) -> list:
        return [e for e in self.entries if e.kind == "decision"]
