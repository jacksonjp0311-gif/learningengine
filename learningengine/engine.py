"""Minimal engine loop.

Acquires facts into a ConsolidatingStore, runs queries, and emits a cost log
in the pinned instrument format. This is a structural evolution, not a
registered amortization run. No A is computed here.
"""

from __future__ import annotations
import time
from dataclasses import dataclass

from .hd import code_from_text
from .consolidate import ConsolidatingStore
from .costlog import CostLog


@dataclass
class Task:
    idx: int
    text: str
    query: str
    expected: str


def _cpu() -> float:
    return time.perf_counter()


class Engine:
    def __init__(self, capacity: int = 64) -> None:
        self.store = ConsolidatingStore(capacity=capacity)
        self.log = CostLog()
        self.arm = "continual"
        self.seed = 0

    def acquire(self, task: Task) -> None:
        t0 = _cpu()
        code = code_from_text(task.text, name=f"t{task.idx}")
        self.store.add(code)
        elapsed = _cpu() - t0
        self.log.add(self.arm, self.seed, task.idx, "acquisition", "cpu_s", elapsed)
        self.log.add(self.arm, self.seed, task.idx, "storage", "codes", 1.0)

    def query(self, task: Task) -> tuple[str, bool]:
        t0 = _cpu()
        q = code_from_text(task.query)
        hits = self.store.query(q, k=3)
        elapsed = _cpu() - t0
        self.log.add(self.arm, self.seed, task.idx, "retrieval", "cpu_s", elapsed)
        # simple exact-name check for the sketch; real accuracy is defined later
        top_name = hits[0][0].name if hits else ""
        correct = task.expected in top_name or task.expected in (hits[0][0].name if hits else "")
        self.log.add(
            self.arm, self.seed, task.idx, "verification", "checks", 1.0,
            censored=0 if correct else 1,
        )
        return top_name, correct

    def run(self, tasks: list[Task], seed: int = 0) -> CostLog:
        self.seed = seed
        for t in tasks:
            self.acquire(t)
            self.query(t)
            # maintenance charge proportional to examined set
            self.log.add(
                self.arm, self.seed, t.idx, "maintenance", "cpu_s",
                0.0001 * self.store.examined,
            )
        return self.log
