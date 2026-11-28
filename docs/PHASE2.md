# Phase 2 — Cost control and consolidation

**Status:** started (primitives only)

## What landed

- `learningengine/consolidate.py`: `ConsolidatingStore` folds the weakest active code into a cluster whose summary remains in the active set. Query still examines only the active set.
- Cluster summary is an OR-bundle, so the cluster stays addressable without scanning members on every query.

## Pre-registered local prediction (P2)

**Prediction P2.** With consolidation enabled and capacity 64:

- Examined remains ≤ 64 after 4096 facts.
- A query that matches a consolidated member still returns the cluster summary in the top-k (no full member scan).
- CPU for the same query workload stays within the P1 flat band (α ≤ 0.2).

**Decision rule.** If examined exceeds capacity or the matching summary is missed, consolidation is incorrect and Phase 2 stops. No amortization run until P1 and P2 both pass on fresh seeds.

## Not yet

- No cost-log emission in instrument format.
- No registered gate.
- Strength-based promotion into clusters is not yet adaptive.

## Next

Run P1 then P2 on fresh seeds. If both pass, emit a cost-log skeleton compatible with `python -m amortization` for a future Phase 3 pre-registration.
