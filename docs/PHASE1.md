# Phase 1 — Bounded hyperdimensional substrate

**Status:** started

## What landed

- `learningengine/hd.py`: fixed-dimension binary HD codes (XOR bind, OR bundle).
- `BoundedStore`: active set of fixed capacity (default 64). New codes displace the weakest. Long-term store is not scanned on query.
- Query cost is O(capacity), independent of total knowledge.
- Strength weighting and decay present so hits can reinforce without growing the examined set.

## Pre-registered local-scaling prediction (written before any measurement run)

**Prediction P1.** On a sequence of N unrelated facts (N ∈ {64, 256, 1024, 4096}) with capacity fixed at 64:

- Examined codes per query = 64 for all N > 64.
- Task CPU and work for a fixed query workload remain flat (scaling exponent α ≤ 0.2 from 256 → 4096) when only the active set is scanned.
- If long-term is also scanned, α rises toward the G59 residual.

**Decision rule.** If the active-only arm is not flat (α upper CI > 0.2), the bound is insufficient and Phase 1 stops for redesign. No full amortization run is permitted until this local check passes.

**Seeds.** Fresh seeds only. Dev numbers are not evidence.

## Not yet

- No cost log emitted in the instrument format.
- No registered amortization gate.
- No claim that A > 0.

## Next

Local scaling measurement against P1, then either tighten the bound or proceed to cost-log emission for a future gate.
