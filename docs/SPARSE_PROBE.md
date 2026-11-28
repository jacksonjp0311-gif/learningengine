# Sparse / relevance-dependent binding probe

**Status:** local probe. Not a registered gate.

## Idea

Binary XOR with uniform scoring makes integration cost flat. Sparse binding charges fewer operations when the new code overlaps existing active structure.

## Local result (15 seeds, 8001–8015)

Ops proxy (higher = more expensive to integrate):

| Probe | Mean ops |
|-------|----------|
| Empty store | 64.0 |
| Far / orthogonal | 62.7 |
| Near variant | 54.7 |
| Family (shared tokens) | 50.9 |

Far > near on 15/15 seeds. Far > family on 15/15 seeds.

## What this suggests

A relevance-weighted bind creates a gradient: facts that rhyme with the store are cheaper to absorb than orthogonal ones. This is the intake asymmetry the uniform XOR geometry lacked.

## Not yet

- Not under the pinned amortization instrument.
- Not a claim that A > 0 for acquisition.
- Requires a pre-registered gate before any amortization number is treated as evidence.

Next: freeze a rule that contrasts relevance-weighted continual vs uniform reference on an expanding pool, then measure.
