# G9 — greater field (frozen before run)

**Frozen:** 2026-11-28.

## What

`Greater` combines relevance-weighted intake and reuse write-back. Curriculum mixes new facts and exact repeats so both mechanisms can fire. Cost is measured CPU with a heavier burn so the signal can clear timer noise.

## Contrast

- Continual: `Greater` (discount + reuse).
- Reference: uniform burn, no reuse (re-integrates every time, fixed work).
- Seeds: 15 (9201–9215).
- Tasks: 32 unique facts, each seen twice (64 tasks).
- Instrument: `70297af`.

## Decision rule

Pass only if lower 95% CI of A > 0 on CPU seconds. Otherwise HOLD.
