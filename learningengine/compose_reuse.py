"""Compositional reuse.

Acquire two facts, bind them, store the result. On a later identical
compositional query, if the composed code hits, skip the re-bind.
"""

from __future__ import annotations
import time
from .indexed import IndexedStore
from .hd import code_from_text
from .costlog import CostLog


class ComposeReuse:
    def __init__(self) -> None:
        self.store = IndexedStore(capacity=64, candidates=8)
        self.composed: set[str] = set()

    def run_triple(self, a: str, b: str, query: str, task: int, log: CostLog, arm: str, seed: int, repeat: bool) -> None:
        key = f"{a}|{b}"
        # retrieval always
        t0 = time.perf_counter()
        q = code_from_text(query)
        hits = self.store.query(q, k=1)
        ret = time.perf_counter() - t0
        log.add(arm, seed, task, "retrieval", "cpu_s", ret)
        if repeat and key in self.composed and hits:
            log.add(arm, seed, task, "acquisition", "cpu_s", 0.0)
            return
        # acquire both and bind
        t0 = time.perf_counter()
        ca = code_from_text(a, name=a[:16])
        cb = code_from_text(b, name=b[:16])
        self.store.add(ca)
        self.store.add(cb)
        composed = ca.bind(cb)
        composed.name = key
        self.store.add(composed)
        self.composed.add(key)
        acq = time.perf_counter() - t0
        log.add(arm, seed, task, "acquisition", "cpu_s", acq)
