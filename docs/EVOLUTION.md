# Evolution log

## 2026-11-28 — cost-log contract confirmed

Minimal engine (`learningengine/engine.py`) acquires into `ConsolidatingStore`, runs queries, and emits a CSV via `CostLog`.

- Format matches pinned instrument columns: `arm,seed,task,component,resource,amount,censored`.
- Dev run produced 395 rows (`examples/emit_log.py`).
- Examined stayed at capacity after the off-by-one fix.
- This is a structural confirmation only. Not a registered run. Not evidence of A.

## 2026-11-28 — field that remembers what it composed

`learningengine/field.py` adds the loop that can amortize:

- Acquire into the consolidating store.
- Query only the active set.
- Compose by binding; write the result back as a new code.
- Strengthen hits, decay unused.
- Every action leaves a receipt.
- Examined remains ≤ capacity.

Dev demo composed `t1⊗t2` and held the bound. Accuracy matching in the sketch is naive and not claimed. This is the structure that can get cheaper at learning; it has not yet been measured under the instrument.

Next: fresh-seed local checks, then freeze Phase 3 only if they pass.
