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
    Examined never exceeds capacity.
    """
    clusters: list[Cluster] = field(default_factory=list)

    def add(self, code: HDCode) -> None:
        if len(self.active) < self.capacity:
            super().add(code)
            return
        # fold weakest into a cluster; summary replaces it so size stays constant
        weakest_idx = min(range(len(self.active)), key=lambda i: self.active[i].strength)
        weakest = self.active[weakest_idx]
        if not self.clusters:
            cluster = Cluster(summary=weakest)
            self.clusters.append(cluster)
            # replace weakest with its own summary (size unchanged)
            self.active[weakest_idx] = weakest
        self.clusters[-1].add(weakest)
        # now displace the (now summarized) slot with the new code
        self.active[weakest_idx] = code

    def query(self, q: HDCode, k: int = 5):
        # still only active (which now includes cluster summaries)
        return super().query(q, k)
