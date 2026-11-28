# G3 — reuse on repeats (frozen before run)

**Frozen:** 2026-11-28.

## Change

G2 residual is small but negative. G3 adds a reuse path: if the text was already acquired and the query hits, acquisition cost is zero. Curriculum includes exact repeats so prior learning can pay.

## Contrast

- Continual: `ReuseStore` (indexed, skip acquisition on known hit).
- Reference: empty-start (re-acquires every task).
- Resource: CPU seconds.
- Seeds: 7 fresh (3001–3007).
- Tasks: 16 unique facts, each repeated once (32 tasks). Order fixed per seed.
- Instrument: `70297af`.

## Decision rule

Pass only if lower 95% CI of A > 0. Otherwise HOLD. Result retained.
