"""Reuse path.

If a query hits an existing code above a threshold, acquisition is skipped.
This is the mechanism that can make prior learning reduce later cost.
Not yet measured under the instrument.
"""

from __future__ import annotations
import time
from .indexed import IndexedStore
from .hd import HDCode, code_from_text
from .costlog import CostLog
from .engine import Task


class ReuseStore:
    def __init__(self, capacity: int = 64, candidates: int = 8, hit_threshold: float = 0.0) -> None:
        self.store = IndexedStore(capacity=capacity, candidates=candidates)
        self.hit_threshold = hit_threshold
        self.known: set[str] = set()

    def acquire_or_reuse(self, task: Task, log: CostLog, arm: str, seed: int) -> bool:
        q = code_from_text(task.query)
        t0 = time.perf_counter()
        hits = self.store.query(q, k=1)
        ret = time.perf_counter() - t0
        log.add(arm, seed, task.idx, "retrieval", "cpu_s", ret)
        if hits and hits[0][1] >= self.hit_threshold and task.text in self.known:
            # already have it; no acquisition
            log.add(arm, seed, task.idx, "acquisition", "cpu_s", 0.0)
            return True
        t0 = time.perf_counter()
        code = code_from_text(task.text, name=f"t{task.idx}")
        self.store.add(code)
        self.known.add(task.text)
        acq = time.perf_counter() - t0
        log.add(arm, seed, task.idx, "acquisition", "cpu_s", acq)
        return False

    @property
    def examined(self) -> int:
        return self.store.examined
