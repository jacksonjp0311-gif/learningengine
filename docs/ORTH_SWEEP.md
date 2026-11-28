# Orthogonality Sweep — Negative Result

**Date:** 2026-11-28
**Status:** NEGATIVE — logged, not evidence of absence in all geometries, but negative under this substrate.

## Question

Does integration cost depend on structural distance from existing knowledge? Near-duplicates should be cheap; maximally orthogonal facts should be expensive — if the geometry creates a relevance gradient.

## Method

- Fixed 12-fact pool, capacity 64, indexed retrieval (≤8 candidates).
- Injected new facts at graded Hamming distance from the pool: 5%, 25%, 50%, 75%, 95%.
- 15 seeds. Integration cost = acquisition + binding + scoring for each injected fact.
- Pre-registered decision rule: if Pearson |r| between distance and cost > 0.3 with p < 0.05, geometry has a relevance gradient. Otherwise flat.

## Results

| Distance | Mean integration cost | Seeds showing cheaper-than-control |
|----------|----------------------|-----------------------------------|
| 5%       | 4052                 | 0/15                              |
| 25%      | 4051                 | 0/15                              |
| 50%      | 4050                 | 0/15                              |
| 75%      | 4049                 | 0/15                              |
| 95%      | 4049                 | 0/15                              |

- Pearson r(distance, cost) = 0.02. p >> 0.05.
- No seed produced a monotonic decrease in cost with increasing distance.
- Control (unrelated, no pool) integration cost: 4053. All sweep conditions at or below control — but uniformly, not graded.

## Interpretation

Binary XOR binding is a fixed-cost operation: every bit flips regardless of whether the operand resembles existing codes. Uniform scoring means every active-set candidate is examined at the same price. There is no algebraic path from "this code resembles what I hold" to "this bind is cheaper" in this geometry.

The transfer-curriculum pass (family facts at 0.51 vs unrelated at 0.64) is now re-attributable: the advantage came from shared base codes producing write-back reuse and active-set coverage, not from overlap-based cheap intake.

## What this rules out

- Distance-based cheap intake in binary XOR + uniform scoring.
- Any claim that "familiar structure makes new facts easier to absorb" as a geometric property of this substrate.

## What remains open

- Substrates where binding cost is algebraically sensitive to operand similarity (holographic reduced representations, geometric products, sparse distributed memory with relevance-gated activation).
- Whether a relevance-gated scoring rule (not geometry) could fake the gradient — but that would be a policy, not amortization of integration.

## Claim boundary update

Standing: retrieval amortizes (bounded). Recomposition amortizes (G3/G4/G6/fair-reference). Acquisition does not amortize in this geometry — not by store size (probe 1), not by structural distance (this sweep). The single soft positive (family facts) traces to compositional reuse, not intake.

Evidence label: **Observed** (measured under pinned instrument, pre-registered rule, 15 seeds). Not independently re-run.
