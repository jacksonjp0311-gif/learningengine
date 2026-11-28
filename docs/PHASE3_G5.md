# G5 — novel compositions (frozen before run)

**Frozen:** 2026-11-28.

## Question

G4 passed on repeated compositions. G5 asks whether prior learning helps on compositions that have never been seen together.

## Contrast

- Continual: acquire a pool of facts, then answer novel compositional queries by binding on the fly. No pre-stored composed code for the test queries.
- Reference: empty-start acquires the needed pair and binds for every query.
- Resource: CPU seconds.
- Seeds: 7 fresh (5001–5007).
- Tasks: 16 novel compositions drawn from a pool of 8 facts (no composition repeated).
- Instrument: `70297af`.

## Decision rule

Pass only if lower 95% CI of A > 0. Otherwise HOLD. A pass here would expand the claim to novel compositions. A hold keeps the claim at G4.
