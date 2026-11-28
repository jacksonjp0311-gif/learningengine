# Evolution log

## 2026-11-28 — cost-log contract confirmed

Minimal engine emits instrument-compatible CSV. Structural only.

## 2026-11-28 — field that remembers what it composed

Field acquires, queries the active set, binds and writes compositions back, strengthens hits, decays unused. Bound held. Accuracy not claimed.

## 2026-11-28 — fresh-seed local scaling (P1 and P2)

7 fresh seeds. Capacity 64.

- P1: examined = 64, alphas all ≤ 0.019. Pass.
- P2: examined = 64 after 4096 under consolidation. Pass.

Receipt: `artifacts/p1_p2_fresh.json`. Local scaling only. Not amortization.

## 2026-11-28 — empty-start reference arm

`EmptyStart` clears the store before every task. Paired emission with `Field` produces a single instrument-format CSV containing both arms. Format confirmed. Not a measurement of A.

The contrast the instrument requires now exists structurally. Phase 3 remains a draft until curricula, accuracy, and decision rules are frozen before any run.
