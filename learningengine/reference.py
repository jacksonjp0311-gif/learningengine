"""Empty-start reference arm.

Same engine interface as Field, but no state is carried between tasks.
Used as the baseline for a future amortization contrast. Not a registered run.
"""

from __future__ import annotations

from .hd import code_from_text
from .consolidate import ConsolidatingStore
from .costlog import CostLog
from .engine import Task


class EmptyStart:
    """Reference: store is cleared before every task."""

    def __init__(self, capacity: int = 64) -> None:
        self.capacity = capacity
        self.log = CostLog()
        self.arm = "empty"
        self.seed = 0

    def run_task(self, task: Task) -> bool:
        store = ConsolidatingStore(capacity=self.capacity)
        code = code_from_text(task.text, name=f"t{task.idx}")
        store.add(code)
        self.log.add(self.arm, self.seed, task.idx, "acquisition", "codes", 1.0)
        q = code_from_text(task.query)
        hits = store.query(q, k=5)
        self.log.add(self.arm, self.seed, task.idx, "retrieval", "examined", float(store.examined))
        correct = any(task.expected in (h[0].name or "") for h in hits[:3])
        self.log.add(
            self.arm, self.seed, task.idx, "verification", "checks", 1.0,
            censored=0 if correct else 1,
        )
        return correct

    def run(self, tasks: list[Task], seed: int = 0) -> CostLog:
        self.seed = seed
        for t in tasks:
            self.run_task(t)
        return self.log
