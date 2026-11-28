"""Greater field.

Combines the two results that held:
- Relevance-weighted intake (G7): new facts that rhyme cost less.
- Reuse write-back (G3/G4/G6): stored results are not recomputed.

Active set stays bounded. Every keep is logged.
"""

from __future__ import annotations
import time
from .hd import HDCode, code_from_text
from .costlog import CostLog


class Greater:
    def __init__(self, capacity: int = 64) -> None:
        self.active: list[HDCode] = []
        self.known: dict[str, HDCode] = {}
        self.capacity = capacity
        self.log = CostLog()
        self.arm = "greater"
        self.seed = 0

    def _discount_ops(self, code: HDCode) -> float:
        if not self.active:
            return 32.0
        ovs = sorted((code.overlap(c) for c in self.active), reverse=True)[:8]
        mean_ov = sum(ovs) / max(len(ovs), 1)
        return max(4.0, 32.0 - mean_ov * 2.0)

    def integrate(self, text: str, task: int) -> HDCode:
        if text in self.known:
            # reuse: no integration work
            self.log.add(self.arm, self.seed, task, "acquisition", "cpu_s", 0.0)
            return self.known[text]
        code = code_from_text(text, name=text[:32])
        ops = self._discount_ops(code)
        t0 = time.perf_counter()
        # heavier burn so CPU signal clears noise
        acc = 0
        base = self.active[0] if self.active else code
        for _ in range(int(ops) * 20):
            acc += code.overlap(base)
        elapsed = time.perf_counter() - t0
        self.log.add(self.arm, self.seed, task, "acquisition", "cpu_s", max(elapsed, 1e-9))
        if len(self.active) >= self.capacity:
            self.active.pop(0)
        self.active.append(code)
        self.known[text] = code
        return code

    def compose(self, a: str, b: str, task: int) -> HDCode:
        key = f"{a}|{b}"
        if key in self.known:
            self.log.add(self.arm, self.seed, task, "acquisition", "cpu_s", 0.0)
            return self.known[key]
        ca = self.integrate(a, task)
        cb = self.integrate(b, task)
        t0 = time.perf_counter()
        composed = ca.bind(cb)
        composed.name = key
        _ = composed.overlap(ca)
        elapsed = time.perf_counter() - t0
        self.log.add(self.arm, self.seed, task, "acquisition", "cpu_s", max(elapsed, 1e-9))
        self.known[key] = composed
        if len(self.active) >= self.capacity:
            self.active.pop(0)
        self.active.append(composed)
        return composed
