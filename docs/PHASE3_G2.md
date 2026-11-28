# G2 — indexed retrieval (frozen before run)

**Frozen:** 2026-11-28. Pre-registration for the second instrument run. No results known at freeze.

## Change from G1

G1 residual was retrieval: continual scored the full active set (64) while empty scored 1. G2 uses `IndexedStore`: query hashes to one bucket and scores at most 8 candidates. Examined per query is constant.

## Contrast

- Continual: `IndexedStore` (capacity 64, candidates 8).
- Reference: `EmptyStart` equivalent (single-code store per task).
- Resource: CPU seconds.
- Seeds: 7 fresh (2001–2007), paired.
- Tasks: 32.
- Instrument: same pin `70297af`.

## Decision rule

Pass only if lower 95% CI of A > 0. Otherwise HOLD. Result retained. No post-hoc change.
