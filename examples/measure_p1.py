"""P1 local-scaling measurement harness.

Pre-registered in docs/PHASE1.md. This script times queries at increasing N
with fixed capacity. Output is a JSON receipt. Dev runs are not evidence;
use fresh seeds for any claim.

Does not emit an amortization cost log. Local scaling only.
"""

from __future__ import annotations
import json
import time
from pathlib import Path

from learningengine import code_from_text, BoundedStore


def time_queries(n: int, capacity: int, n_queries: int = 100, seed: int = 0) -> dict:
    store = BoundedStore(capacity=capacity)
    for i in range(n):
        store.add(code_from_text(f"fact {i} topic {i % 13} seed {seed}", name=f"f{i}"))
    queries = [code_from_text(f"fact {i} topic {i % 13} seed {seed}") for i in range(0, n, max(1, n // n_queries))]
    t0 = time.perf_counter()
    for q in queries[:n_queries]:
        store.query(q, k=5)
    elapsed = time.perf_counter() - t0
    return {
        "n": n,
        "capacity": capacity,
        "examined": store.examined,
        "total": store.total,
        "queries": min(n_queries, len(queries)),
        "cpu_s": elapsed,
        "seed": seed,
    }


def main() -> None:
    Ns = [64, 256, 1024, 4096]
    capacity = 64
    seed = 42  # replace with fresh seed for evidence
    rows = [time_queries(n, capacity, seed=seed) for n in Ns]
    # rough scaling 256 -> 4096
    r256 = next(r for r in rows if r["n"] == 256)
    r4096 = next(r for r in rows if r["n"] == 4096)
    ratio = r4096["cpu_s"] / max(r256["cpu_s"], 1e-9)
    # N multiplies by 16; alpha from ratio = 16^alpha
    import math
    alpha = math.log(ratio) / math.log(16) if ratio > 0 else 0.0
    out = {
        "prediction": "P1",
        "rows": rows,
        "alpha_256_to_4096": alpha,
        "pass": alpha <= 0.2 and all(r["examined"] == capacity for r in rows if r["n"] > capacity),
        "note": "dev seed; not evidence",
    }
    path = Path("artifacts/p1_local.json")
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(out, indent=2))
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
