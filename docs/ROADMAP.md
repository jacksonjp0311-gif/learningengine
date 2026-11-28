# LearningEngine Roadmap

## Goal

**Achieve positive learning amortization (A > 0) under the pinned, pre-registered instrument from the `learning-amortization` repository, with independent verification.**

A = 1 − C_cont / C_base, where both arms reach matched accuracy. Positive A means prior learning reduced the cost of subsequent learning after full accounting for state carriage, maintenance, and evaluation.

Success criterion: at least one registered gate with lower confidence interval of A > 0 on the compositional curriculum, confirmed by independent verifier branch, with zero wrong answers and no retention regression.

## Why this is the next step

PacketLM G59 (HOLD) localized the residual cost: state carriage and per-evaluation slowdown (ρ) dominate once recall is no longer the bottleneck. Further optimization of the current partitioned binary packet representation is not the path. The switch rule requires a different mathematical substrate that keeps active memory and search cost from growing with library size.

## Evolutionary path

### Phase 0 — Instrument lock and baseline (in progress)
- [x] Pin the exact learning-amortization instrument commit used for PacketLM G59. See `docs/INSTRUMENT.md` (tag `instrument-v1` = `70297af`).
- [ ] Reproduce the G59 cost decomposition on this repo to confirm the baseline is identical.
- [x] Define the first pre-registered prediction for the new geometry before any measurement that could affect results. See `docs/PHASE1.md` (P1).

### Phase 1 — Bounded hyperdimensional substrate (started)
- [x] Extend Packet interface with fixed-dimension binary HD codes (XOR bind, OR bundle). See `learningengine/hd.py`.
- [x] Explicit working-set bound (`BoundedStore`, capacity 64). Query examines only the active set. Long-term is not scanned.
- [x] Local scaling harness: `examples/measure_p1.py` (dev seed; not evidence). Pre-registered P1: active-only α ≤ 0.2 from 256 → 4096.
- [ ] Fresh-seed run of P1. If upper CI on α > 0.2, stop and redesign. No full amortization until this passes.

### Phase 2 — Cost control and consolidation (started)
- [x] `ConsolidatingStore` folds weakest active code into a cluster whose summary remains in the active set. See `learningengine/consolidate.py` and `docs/PHASE2.md` (P2).
- [ ] Adaptive strength-based promotion.
- [ ] Track ρ and state-carriage terms separately.
- [ ] Fresh-seed check of P2 (examined stays ≤ capacity; matching summary is returned).

### Phase 3 — First registered gate (draft structure only)
- [x] Cost-log emitter matching instrument CSV format: `learningengine/costlog.py`.
- [x] Draft pre-registration skeleton: `docs/PHASE3_DRAFT.md` (not registered; no run).
- [ ] Freeze exact flags, curricula, seeds, and decision rules only after P1 and P2 pass on fresh seeds.
- [ ] Run under the pinned instrument. Retain the failure if A remains negative.
- [ ] Independent verification on a `verify-*` branch.

### Phase 4 — Iterate or switch
- If A > 0 with positive lower CI: replicate on independent seeds and additional curricula.
- If still negative: decompose again (carriage vs. evaluation vs. maintenance) and either tighten the bound or switch substrate. Do not continue unbounded optimization of a failing representation.

## Non-goals

- General intelligence claims.
- Unbounded library growth without cost control.
- Post-hoc changes to decision rules after a registered run.
- Treating dev-seed results as evidence.

## Success metrics (in order)

1. Local scaling exponents on unrelated state ≤ 0.2 (or material improvement vs. G59 baseline).
2. ρ remains bounded as knowledge grows.
3. First registered gate with A > 0 and lower CI > 0 on compositional curriculum.
4. Independent verification reproduces the result.
5. Retention of the same property on longer or mixed curricula.

## Operating rules

- Every keep is gated.
- Every registered run leaves a receipt.
- Failures are retained.
- Predictions and decision rules are written before the run.
- Builder and verifier are separate.
- Claim boundaries stay on every surface.

Local-first. Evidence-gated. The measurement is the center.
