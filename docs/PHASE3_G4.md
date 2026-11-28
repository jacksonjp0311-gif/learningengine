# G4 — compositional reuse (frozen before run)

**Frozen:** 2026-11-28.

## Change from G3

G3 passed on exact repeats. G4 requires composition: two facts are acquired, a third query is answered by binding them, and the composed result is written back. Later identical compositional queries must be cheaper than empty-start.

## Contrast

- Continual: acquire A, acquire B, bind and store A⊗B, then on repeat of the compositional query skip re-bind if the composed code hits.
- Reference: empty-start re-acquires and re-binds every time.
- Resource: CPU seconds.
- Seeds: 7 fresh (4001–4007).
- Tasks: 8 compositional triples, each repeated once.
- Instrument: `70297af`.

## Decision rule

Pass only if lower 95% CI of A > 0. Otherwise HOLD. Result retained. No expansion of claim beyond this curriculum.
