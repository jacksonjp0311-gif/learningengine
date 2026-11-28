"""Consolidation: move stable codes out of the active set.

Keeps the examined set small while retaining access via a cluster summary
that stays in the active set. Not yet under the amortization instrument.
"""

from __future__ import annotations
from dataclasses import dataclass, field

from .hd import HDCode, BoundedStore


@dataclass
class Cluster:
    summary: HDCode
    members: list[HDCode] = field(default_factory=list)
    hits: int = 0

    def add(self, code: HDCode) -> None:
        self.members.append(code)
        # OR-bundle into summary so the cluster remains queryable
        self.summary = self.summary.bundle(code)


@dataclass
class ConsolidatingStore(BoundedStore):
    """Active set holds either raw codes or cluster summaries.

    When capacity is reached, the weakest raw code is folded into a cluster
    whose summary stays in the active set. Query still examines only active.
    """
    clusters: list[Cluster] = field(default_factory=list)

    def add(self, code: HDCode) -> None:
        if len(self.active) < self.capacity:
            super().add(code)
            return
        # fold weakest into a cluster instead of pure displace
        weakest_idx = min(range(len(self.active)), key=lambda i: self.active[i].strength)
        weakest = self.active.pop(weakest_idx)
        if not self.clusters:
            summary = weakest
            cluster = Cluster(summary=summary)
            self.clusters.append(cluster)
            self.active.append(summary)  # summary stays queryable
        self.clusters[-1].add(weakest)
        self.active.append(code)

    def query(self, q: HDCode, k: int = 5):
        # still only active (which now includes cluster summaries)
        return super().query(q, k)
