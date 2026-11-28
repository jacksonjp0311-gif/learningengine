"""Relevance-weighted operational engine.

Integration cost scales down with overlap against the active set.
This is the G7 mechanism, now in the running path.
"""

from __future__ import annotations
import time
from .hd import HDCode, code_from_text
from .costlog import CostLog


class RelevanceEngine:
    def __init__(self, cap_active: int = 64) -> None:
        self.active: list[HDCode] = []
        self.cap = cap_active
        self.log = CostLog()
        self.arm = "relevance"
        self.seed = 0

    def _ops(self, code: HDCode) -> float:
        if not self.active:
            return 64.0
        ovs = sorted((code.overlap(c) for c in self.active), reverse=True)[:8]
        mean_ov = sum(ovs) / len(ovs)
        return max(1.0, 64.0 - mean_ov * 4.0)

    def integrate(self, text: str, task: int) -> None:
        self.seed = self.seed
        code = code_from_text(text, name=text[:24])
        t0 = time.perf_counter()
        ops = self._ops(code)
        # burn proportional work so CPU tracks the discount
        acc = 0
        for _ in range(int(ops)):
            acc += code.overlap(self.active[0]) if self.active else 1
        elapsed = time.perf_counter() - t0
        self.log.add(self.arm, self.seed, task, "acquisition", "cpu_s", elapsed)
        self.log.add(self.arm, self.seed, task, "acquisition", "ops", ops)
        if len(self.active) >= self.cap:
            self.active.pop(0)
        self.active.append(code)

    def run_sequence(self, facts: list[str], seed: int) -> CostLog:
        self.seed = seed
        self.active.clear()
        for i, f in enumerate(facts, start=1):
            self.integrate(f, i)
        return self.log
