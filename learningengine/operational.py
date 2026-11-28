"""Operational engine.

Uses the indexed store that cleared G5b. Acquires a pool, binds novel pairs
on the fly, writes compositions back, and emits instrument-format costs.
This is the path that passed. It is not a new claim.
"""

from __future__ import annotations
import time
from .indexed import IndexedStore
from .hd import HDCode, code_from_text
from .costlog import CostLog


class Operational:
    def __init__(self, capacity: int = 128, candidates: int = 8) -> None:
        self.store = IndexedStore(capacity=capacity, candidates=candidates)
        self.codes: dict[str, HDCode] = {}
        self.log = CostLog()
        self.arm = "operational"
        self.seed = 0

    def acquire_pool(self, facts: list[str], seed: int) -> None:
        self.seed = seed
        t0 = time.perf_counter()
        for f in facts:
            if f not in self.codes:
                c = code_from_text(f, name=f)
                self.store.add(c)
                self.codes[f] = c
        self.log.add(self.arm, seed, 0, "acquisition", "cpu_s", time.perf_counter() - t0)

    def compose_novel(self, a: str, b: str, task: int) -> HDCode:
        t0 = time.perf_counter()
        self.store.query(code_from_text(f"{a}x{b}"), k=1)
        self.log.add(self.arm, self.seed, task, "retrieval", "cpu_s", time.perf_counter() - t0)
        t0 = time.perf_counter()
        ca = self.codes[a]
        cb = self.codes[b]
        composed = ca.bind(cb)
        composed.name = f"{a}|{b}"
        self.store.add(composed)
        self.log.add(self.arm, self.seed, task, "acquisition", "cpu_s", time.perf_counter() - t0)
        return composed

    def status(self) -> dict:
        return {
            "pool": len(self.codes),
            "examined": self.store.examined,
            "total": self.store.total,
            "log_rows": len(self.log),
        }
