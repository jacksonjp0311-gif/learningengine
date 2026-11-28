"""Bounded hyperdimensional substrate.

Fixed-dimension binary codes. Active set is explicitly bounded so the
number of codes examined on a query does not grow with total knowledge.

This is the Phase 1 geometry. It is not yet under the amortization
instrument. Local scaling only until a pre-registered prediction exists.
"""

from __future__ import annotations
import hashlib
from dataclasses import dataclass, field
from typing import Iterable

from .packets import Packet, BITS, hash_to_bits


@dataclass
class HDCode:
    """Fixed-dimension binary hypervector. Same bit width as Packet for now."""
    bits: bytes
    count: int
    name: str = ""
    strength: float = 1.0

    @classmethod
    def from_packet(cls, p: Packet, name: str = "") -> HDCode:
        return cls(bits=p.bits, count=p.count, name=name)

    def overlap(self, other: HDCode) -> int:
        return bin(int.from_bytes(self.bits, "big") & int.from_bytes(other.bits, "big")).count("1")

    def score(self, query: HDCode) -> float:
        # size-penalized, then strength-weighted
        raw = 2 * query.overlap(self) - self.count
        return raw * self.strength

    def bind(self, other: HDCode) -> HDCode:
        """XOR binding. Commutative, invertible."""
        a = int.from_bytes(self.bits, "big")
        b = int.from_bytes(other.bits, "big")
        u = a ^ b
        return HDCode(
            bits=u.to_bytes(BITS // 8, "big"),
            count=bin(u).count("1"),
            name=f"{self.name}⊗{other.name}" if self.name or other.name else "",
        )

    def bundle(self, other: HDCode) -> HDCode:
        """OR bundling (majority not used; OR keeps sparse)."""
        a = int.from_bytes(self.bits, "big")
        b = int.from_bytes(other.bits, "big")
        u = a | b
        return HDCode(
            bits=u.to_bytes(BITS // 8, "big"),
            count=bin(u).count("1"),
            name=f"{self.name}+{other.name}" if self.name or other.name else "",
        )


def code_from_text(text: str, name: str = "") -> HDCode:
    p = hash_to_bits(text)
    return HDCode.from_packet(p, name=name or text[:32])


@dataclass
class BoundedStore:
    """Working set of fixed maximum size.

    New codes displace the weakest when the bound is reached.
    Long-term store is separate and not scanned on every query.
    """
    capacity: int = 64
    active: list[HDCode] = field(default_factory=list)
    long_term: list[HDCode] = field(default_factory=list)

    def add(self, code: HDCode) -> None:
        if len(self.active) < self.capacity:
            self.active.append(code)
            return
        # displace weakest
        weakest = min(range(len(self.active)), key=lambda i: self.active[i].strength)
        displaced = self.active.pop(weakest)
        self.long_term.append(displaced)
        self.active.append(code)

    def query(self, q: HDCode, k: int = 5) -> list[tuple[HDCode, float]]:
        """Examine only the active set. Cost is O(capacity), not O(total)."""
        scored = [(c, c.score(q)) for c in self.active]
        scored.sort(key=lambda x: x[1], reverse=True)
        return scored[:k]

    def strengthen(self, code: HDCode, delta: float = 0.1) -> None:
        code.strength = min(code.strength + delta, 10.0)

    def decay(self, factor: float = 0.99) -> None:
        for c in self.active:
            c.strength *= factor

    @property
    def examined(self) -> int:
        return len(self.active)

    @property
    def total(self) -> int:
        return len(self.active) + len(self.long_term)
