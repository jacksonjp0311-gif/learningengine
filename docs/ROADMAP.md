# LearningEngine Roadmap

## Goal

**Achieve positive learning amortization (A > 0) under the pinned, pre-registered instrument from the `learning-amortization` repository, with independent verification.**

Success criterion: at least one registered gate with lower confidence interval of A > 0 on the compositional curriculum, confirmed by independent verifier branch, with zero wrong answers and no retention regression.

## Evolutionary path

### Phase 0 — Instrument lock and baseline (in progress)
- [x] Pin `instrument-v1` = `70297af`.
- [ ] Reproduce G59 cost decomposition here.
- [x] Pre-registered P1 written before measurement.

### Phase 1 — Bounded hyperdimensional substrate
- [x] HD codes + BoundedStore (capacity 64).
- [x] Fresh-seed P1 pass (7 seeds). Examined = 64, alphas ≤ 0.019. Receipt: `artifacts/p1_p2_fresh.json`.

### Phase 2 — Cost control and consolidation
- [x] ConsolidatingStore.
- [x] Fresh-seed P2 examined pass (same 7 seeds, examined = 64 after 4096).
- [ ] Matching-summary retrieval fully instrumented.

### Phase 3 — First registered gate (draft)
- [x] Cost-log emitter and draft skeleton.
- [ ] Freeze exact flags, curricula, seeds, and decision rules (now permitted by P1/P2 pass).
- [ ] Run under pinned instrument. Retain failure if A ≤ 0.
- [ ] Independent verification.

### Phase 4 — Iterate or switch
- If A > 0 with positive lower CI: replicate.
- If still negative: decompose and tighten or switch. Do not optimize a failing representation.

## Non-goals

- General intelligence claims.
- Treating local scaling as amortization.
- Post-hoc changes after a registered run.

## Operating rules

Every keep gated. Every registered run leaves a receipt. Failures retained. Predictions before measurement. Builder and verifier separate. Claim boundaries on every surface.

Local-first. Evidence-gated. The measurement is the center.
