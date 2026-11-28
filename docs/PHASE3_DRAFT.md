# Phase 3 — First registered gate (DRAFT)

**Status:** draft only. Not registered. No run has occurred.

This document becomes a pre-registration only after P1 and P2 pass on fresh seeds and the exact flags, curricula, seeds, and decision rules below are frozen.

## Proposed contrast (not yet locked)

- Continual arm: ConsolidatingStore (capacity 64, cluster summaries in active set).
- Reference arm: empty-start BoundedStore (same engine, no carried state).
- Resource: CPU seconds (task-level).
- Accuracy target: exact match on held-out compositional queries (zero wrong answers).
- Curricula: compositional (primary), unrelated (control), mixed, long.
- Seeds: minimum 7 fresh seeds, paired across arms.
- Instrument: pinned `instrument-v1` = `70297af`. Cost log emitted by `learningengine.costlog.CostLog`.

## Proposed decision rule (not yet locked)

- Pass only if lower 95% paired-bootstrap CI of A > 0 on the compositional curriculum, zero wrong answers, no retention regression on a sealed hold-out.
- Otherwise HOLD. Failure is retained. No post-hoc retune.
- Independent verification on a `verify-*` branch before any claim.

## What must be true before this draft can be registered

1. Fresh-seed P1: active-only α ≤ 0.2 (256 → 4096).
2. Fresh-seed P2: examined ≤ capacity and matching cluster summary is returned.
3. Cost-log emitter produces a file that `python -m amortization` accepts without modification.
4. Exact curricula, accuracy definition, and seeds are written here and committed before the first measurement run.

## Not claimed

No result exists. This is a structure for a future gate, not a result.
