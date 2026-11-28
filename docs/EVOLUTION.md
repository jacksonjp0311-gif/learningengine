# Evolution log

## 2026-11-28 — cost-log contract confirmed

Minimal engine emits instrument-compatible CSV. Structural only.

## 2026-11-28 — field that remembers what it composed

Field acquires, queries the active set, binds and writes compositions back, strengthens hits, decays unused. Bound held. Accuracy not claimed.

## 2026-11-28 — fresh-seed local scaling (P1 and P2)

7 fresh seeds (101, 202, 303, 404, 505, 606, 707). Capacity fixed at 64.

- P1: examined = 64 at 256 and 4096 on every seed. Alphas (256 → 4096) all ≤ 0.019. Pass.
- P2: examined = 64 after 4096 facts under consolidation on every seed. Pass.

Receipt: `artifacts/p1_p2_fresh.json`.

Local scaling only. Not amortization. A has not been computed. The bound flattens examined cost on these seeds. That is the condition required before a Phase 3 draft can be frozen.
