"""Field: the evolving system.

Acquires, queries, composes, and writes successful compositions back as new
codes. Strengthens hits, decays unused. Active set remains capacity-bounded.
Every keep is recorded. This is the loop that can amortize; it has not yet.
"""

from __future__ import annotations
from dataclasses import dataclass, field

from .hd import HDCode, code_from_text
from .consolidate import ConsolidatingStore
from .costlog import CostLog
from .engine import Task


@dataclass
class Receipt:
    task: int
    action: str
    detail: str
    correct: bool | None = None


class Field:
    """A bounded field that can keep what it composed."""

    def __init__(self, capacity: int = 64) -> None:
        self.store = ConsolidatingStore(capacity=capacity)
        self.log = CostLog()
        self.receipts: list[Receipt] = []
        self.arm = "field"
        self.seed = 0

    def acquire(self, text: str, name: str, task: int) -> None:
        code = code_from_text(text, name=name)
        self.store.add(code)
        self.log.add(self.arm, self.seed, task, "acquisition", "codes", 1.0)
        self.receipts.append(Receipt(task, "acquire", name))

    def query(self, text: str, task: int) -> list[tuple[HDCode, float]]:
        q = code_from_text(text)
        hits = self.store.query(q, k=5)
        self.log.add(self.arm, self.seed, task, "retrieval", "examined", float(self.store.examined))
        return hits

    def compose(self, a: HDCode, b: HDCode, task: int) -> HDCode:
        """Bind then bundle. Write the result back if it is new."""
        composed = a.bind(b)
        composed.name = f"{a.name}⊗{b.name}"
        self.store.add(composed)
        self.log.add(self.arm, self.seed, task, "acquisition", "composed", 1.0)
        self.receipts.append(Receipt(task, "compose", composed.name))
        return composed

    def strengthen(self, code: HDCode, task: int) -> None:
        code.strength = min(code.strength + 0.2, 10.0)
        self.receipts.append(Receipt(task, "strengthen", code.name))

    def decay(self) -> None:
        self.store.decay(0.995)

    def run_task(self, task: Task) -> bool:
        self.acquire(task.text, f"t{task.idx}", task.idx)
        hits = self.query(task.query, task.idx)
        correct = any(task.expected in (h[0].name or "") for h in hits[:3])
        if correct and hits:
            self.strengthen(hits[0][0], task.idx)
        self.decay()
        self.receipts.append(Receipt(task.idx, "verify", task.expected, correct))
        self.log.add(
            self.arm, self.seed, task.idx, "verification", "checks", 1.0,
            censored=0 if correct else 1,
        )
        return correct

    def status(self) -> dict:
        return {
            "examined": self.store.examined,
            "total": self.store.total,
            "clusters": len(self.store.clusters),
            "receipts": len(self.receipts),
            "log_rows": len(self.log),
        }
