# Phase 3 — First registered gate (DRAFT)

**Status:** draft. P1 and P2 fresh-seed conditions are satisfied. Not yet registered. No amortization run has occurred.

## Contrast arms (structural)

- Continual: `Field` (consolidating store, capacity 64, compositions written back).
- Reference: `EmptyStart` (store cleared before every task). See `learningengine/reference.py`.
- Paired cost-log emission confirmed in format (`examples/paired_emit.py`). Not evidence of A.

## Still required before registration

1. Exact curricula (compositional primary, unrelated control) written and committed.
2. Accuracy definition locked (exact match, zero wrong answers).
3. Decision rule and seeds frozen in this file before the first measurement run.
4. Instrument acceptance of a real workload log confirmed with `python -m amortization`.

## Decision rule (proposed, not locked)

Pass only if lower 95% paired-bootstrap CI of A > 0 on the compositional curriculum, zero wrong answers, no retention regression. Otherwise HOLD. Failure retained. Independent verification required.

No result exists.
