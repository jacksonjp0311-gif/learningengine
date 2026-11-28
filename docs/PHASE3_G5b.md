# G5b — thickened novel compositions (frozen before run)

**Frozen:** 2026-11-28.

## Why

G5 point estimate was positive but the interval crossed zero. Sixteen tasks and seven seeds left the lower bound negative. G5b uses the same contrast and the same instrument with more data.

## Contrast (identical to G5)

- Continual: acquire a pool once, then bind on the fly for novel pairs. No pre-stored composition for test queries.
- Reference: empty-start acquires and binds the needed pair per query.
- Resource: CPU seconds.
- Seeds: 15 fresh (6001–6015).
- Tasks: 32 novel compositions from a pool of 12 facts (no pair repeated).
- Instrument: `70297af`.

## Decision rule

Pass only if lower 95% CI of A > 0. Otherwise HOLD. No change to the rule after seeing the result.
