# Phase 1 — Bounded hyperdimensional substrate

**Status:** local scaling passed on fresh seeds

## What landed

- `learningengine/hd.py`: fixed-dimension binary HD codes (XOR bind, OR bundle).
- `BoundedStore`: active set of fixed capacity (default 64). New codes displace the weakest. Long-term store is not scanned on query.
- Query cost is O(capacity), independent of total knowledge.

## Pre-registered local-scaling prediction

**Prediction P1.** Capacity fixed at 64. Active-only α ≤ 0.2 from 256 → 4096. Examined = 64 for N > 64.

## Fresh-seed result (7 seeds: 101, 202, 303, 404, 505, 606, 707)

Receipt: `artifacts/p1_p2_fresh.json`

- Examined = 64 at both 256 and 4096 on every seed.
- Alphas (256 → 4096): −0.0258, −0.0030, 0.0004, 0.0190, −0.0587, −0.0015, −0.0012.
- All ≤ 0.2. P1 passes.

This is local scaling only. It is not amortization. It does not compute A.

## Next

P2 also passed on the same seeds (see Phase 2). Phase 3 draft may now be considered for freezing, but only after the exact curricula, accuracy definition, and decision rules are written and committed before any measurement run.
