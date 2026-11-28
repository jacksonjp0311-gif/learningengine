# G8 — relevance engine, CPU time (frozen before run)

**Frozen:** 2026-11-28.

## Change

G7 used operation counts. G8 runs the same relevance discount inside `RelevanceEngine` and charges measured CPU seconds. Work burned is proportional to the discounted ops so wall-clock tracks the mechanism.

## Contrast

- Continual: `RelevanceEngine` (overlap discount).
- Reference: same engine path with discount disabled (fixed 64 ops of work).
- Seeds: 15 (9101–9115).
- Tasks: 48 facts, expanding.
- Instrument: `70297af`.

## Decision rule

Pass only if lower 95% CI of A > 0 on CPU seconds. Otherwise HOLD.
