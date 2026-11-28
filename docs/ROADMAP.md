# Roadmap — learningengine

## Goal

Achieve positive learning amortization (A > 0, lower CI > 0) under the pinned instrument, with the acquisition-cost term itself dropping across the learner's life — not only retrieval and recomposition.

## Phase 0 — Instrument lock ✅
- Pinned: jacksonjp0311-gif/learning-amortization `instrument-v1` / `70297af`.
- Cost-log format confirmed. Paired emission (continual vs reference) working.

## Phase 1 — Bounded HD substrate ✅
- Fixed-dimension binary codes, capacity-bounded active set (64).
- P1/P2 passed on 7 fresh seeds: examined stays 64, α ≤ 0.019 (256→4096).

## Phase 2 — Consolidation ✅
- ConsolidatingStore folds weakest active code into OR-bundle cluster. Bound preserved.
- P2 passed under consolidation.

## Phase 3 — Registered gates

| Gate | Curriculum | A | Decision | Notes |
|------|------------|---|----------|-------|
| G1 | Unrelated, full scan | −2.02 | HOLD | Retrieval residual |
| G2 | Unrelated, indexed ≤8 | −0.18 | HOLD | Retrieval mostly fixed |
| G3 | Exact repeats + reuse | +0.34 | PASS | Reuse amortizes |
| G4 | Repeated compositions | +0.24 | PASS | Reuse amortizes |
| G5 | Novel compositions, thin | +0.10 | HOLD | CI crossed zero |
| G5b | Novel compositions, thick | +0.25 | PASS* | *Demoted: seed artifact under independent re-run |
| G6 | Expanding pool (4→32) | +0.85 | PASS | Survived fair reference (A +0.67) and independent re-run (A +0.996) |
| Fair-ref G6 | Expanding pool vs retaining from-scratch | +0.67 | PASS | Stronger contrast; gap widens with store size |

### Probe results

| Probe | Question | Result |
|-------|----------|--------|
| Acquisition-cost | Does integration drop with store size? | FAIL — flat 0.64 at 200 and 1000 rounds |
| Transfer curriculum | Do family facts integrate cheaper? | PASS — 0.51 vs 0.64, but re-attributed to reuse |
| Orthogonality sweep | Does distance create cheap intake? | FAIL — r = 0.02, uniform cost |

## Phase 4 — Substrate pivot (open)

Binary XOR + uniform scoring cannot make integration sublinear or relevance-sensitive by construction. The next substrate must have an algebraic path from similarity to cost. Candidates:

- Holographic reduced representations (binding ≈ multiply-accumulate, near-free).
- Geometric product (Clifford algebra) — composition is a single multivector op.
- Sparse distributed memory with relevance-gated activation — only near codes fire.

Pre-registration required before any measurement on a new substrate. Instrument stays pinned.

## Operating rules

- Pre-register before measure. Retain failures. Separate builder/verifier. Claim boundaries on every surface. Exact / Observed / Open labels. No auto-promotion on vibes.
