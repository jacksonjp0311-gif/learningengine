# Evolution log

## 2026-11-28 — cost-log contract confirmed

Minimal engine (`learningengine/engine.py`) acquires into `ConsolidatingStore`, runs queries, and emits a CSV via `CostLog`.

- Format matches pinned instrument columns: `arm,seed,task,component,resource,amount,censored`.
- Dev run produced 395 rows (`examples/emit_log.py`).
- Examined stayed at capacity after the off-by-one fix.
- This is a structural confirmation only. Not a registered run. Not evidence of A.

Next: fresh-seed P1/P2, then freeze the Phase 3 draft if both pass.
