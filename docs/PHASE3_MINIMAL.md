# Phase 3 minimal — frozen before measurement

**Frozen:** 2026-11-28. This file is the pre-registration for the first instrument run. No results are known at freeze time.

## Contrast

- Continual arm: `Field` (capacity 64, consolidating, compositions written back).
- Reference arm: `EmptyStart` (store cleared before every task).
- Resource: CPU seconds (acquisition + retrieval + maintenance).
- Seeds: 7 fresh seeds (1001–1007), paired.
- Tasks per seed: 32 unrelated facts (local scaling regime already passed; this is the first full-cost contrast).
- Instrument: `learning-amortization` tag `instrument-v1` = commit `70297af`. Computation of A is performed only by that instrument.

## Decision rule

- Pass only if the instrument reports lower 95% paired-bootstrap CI of A > 0.
- Otherwise HOLD. The result is retained. No post-hoc change to this rule.
- This run is the first instrument application. It is not a claim of learning to learn. Independent verification is still required before any stronger claim.

## What is measured

Full cost to process the sequence under each arm. Accuracy matching is recorded but the primary output is A from the pinned instrument.
