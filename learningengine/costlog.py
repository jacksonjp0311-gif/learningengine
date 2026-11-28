"""Cost-log emitter matching the learning-amortization instrument format.

CSV columns: arm, seed, task, component, resource, amount, censored
Components: acquisition, verification, storage, retrieval, maintenance, execution

This emits the log. It does not compute A. Computation stays in the pinned
instrument (instrument-v1 / 70297af). No registered run has used this yet.
"""

from __future__ import annotations
import csv
from dataclasses import dataclass, field
from pathlib import Path
from typing import Literal

Component = Literal[
    "acquisition", "verification", "storage", "retrieval", "maintenance", "execution"
]


@dataclass
class CostRow:
    arm: str
    seed: int
    task: int
    component: Component
    resource: str
    amount: float
    censored: int = 0


@dataclass
class CostLog:
    rows: list[CostRow] = field(default_factory=list)

    def add(
        self,
        arm: str,
        seed: int,
        task: int,
        component: Component,
        resource: str,
        amount: float,
        censored: int = 0,
    ) -> None:
        self.rows.append(
            CostRow(arm, seed, task, component, resource, amount, censored)
        )

    def write(self, path: str | Path) -> None:
        p = Path(path)
        p.parent.mkdir(parents=True, exist_ok=True)
        with p.open("w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["arm", "seed", "task", "component", "resource", "amount", "censored"])
            for r in self.rows:
                w.writerow([r.arm, r.seed, r.task, r.component, r.resource, r.amount, r.censored])

    def __len__(self) -> int:
        return len(self.rows)
