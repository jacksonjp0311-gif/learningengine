# G5b re-run (same conversation, clean clone)

**Date:** 2026-11-28

## Checks

- Clean clone of `learningengine` and `learning-amortization`.
- Instrument checked out at `70297af`.
- Pre-registration commit `705ecbb` (22:11:15) precedes result commit `0c18e3e` (22:11:29).
- Contrast re-executed from the clean clone: 15 seeds (6001–6015), 32 novel pairs, pool of 12, IndexedStore candidates 8.

## Recomputed result

```
A_32 = +0.2586  [+0.1894, +0.3102]
sign-flip p = 0.00012
break-even: 8
```

Lower CI remains positive. Decision unchanged: PASS.

Point estimate differs slightly from the original receipt (+0.2475) because CPU timings are not deterministic. Sign and interval conclusion match.

## Limits

This is a re-execution in the same environment family, not a fully independent verifier. It confirms the contrast reproduces and the pre-registration order is intact.
