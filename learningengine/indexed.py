"""Fixed-candidate index.

Query hashes into a small number of buckets. Only those candidates are scored.
Examined per query is bounded by a constant (default 8), independent of active-set size.
This targets the G1 residual: retrieval cost growing with the active set.
"""

from __future__ import annotations
import hashlib
from dataclasses import dataclass, field

from .hd import HDCode, code_from_text


def _bucket(code: HDCode, n_buckets: int = 16) -> int:
    h = hashlib.sha256(code.bits).digest()
    return int.from_bytes(h[:2], "big") % n_buckets


@dataclass
class IndexedStore:
    """Active codes placed in hash buckets. Query scores only one bucket."""
    capacity: int = 64
    candidates: int = 8
    n_buckets: int = 16
    buckets: list[list[HDCode]] = field(default_factory=list)
    _count: int = 0

    def __post_init__(self) -> None:
        if not self.buckets:
            self.buckets = [[] for _ in range(self.n_buckets)]

    def add(self, code: HDCode) -> None:
        b = _bucket(code, self.n_buckets)
        bucket = self.buckets[b]
        if len(bucket) >= self.candidates:
            # displace weakest in this bucket
            weakest = min(range(len(bucket)), key=lambda i: bucket[i].strength)
            bucket.pop(weakest)
        else:
            self._count += 1
        bucket.append(code)
        # global cap: if over capacity, drop from fullest bucket
        while self._count > self.capacity:
            fullest = max(range(self.n_buckets), key=lambda i: len(self.buckets[i]))
            if self.buckets[fullest]:
                self.buckets[fullest].pop(0)
                self._count -= 1

    def query(self, q: HDCode, k: int = 5) -> list[tuple[HDCode, float]]:
        b = _bucket(q, self.n_buckets)
        cands = self.buckets[b][: self.candidates]
        scored = [(c, c.score(q)) for c in cands]
        scored.sort(key=lambda x: x[1], reverse=True)
        return scored[:k]

    @property
    def examined(self) -> int:
        return self.candidates

    @property
    def total(self) -> int:
        return self._count
