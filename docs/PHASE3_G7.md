# G7 — relevance-weighted binding (frozen before run)

**Frozen:** 2026-11-28.

## Hypothesis

Uniform scoring made acquisition cost flat. Relevance-weighted binding charges fewer operations when a new code overlaps existing structure. On an expanding pool this should produce A > 0 versus a uniform reference.

## Contrast

- Continual: relevance-weighted integration (ops decrease with mean overlap against active set).
- Reference: uniform integration (fixed ops per new fact, no overlap discount).
- Both retain state. Pool grows. Resource: operation counts as the cost unit (deterministic).
- Seeds: 15 fresh (9001–9015).
- Tasks: 48 new facts into a growing store.
- Instrument: `learning-amortization` `instrument-v1` / `70297af`.

## Decision rule

Pass only if lower 95% paired-bootstrap CI of A > 0. Otherwise HOLD. Result retained. No post-hoc change.
