# G6 — Expanding-Pool Amortization

**Status:** PASS
**Instrument:** learning-amortization `instrument-v1` / `70297af`
**Pre-registration commit:** precedes result commit

## Rule (frozen before run)

- **Curriculum:** Pool starts at 4 facts. Every 8 tasks, 4 new facts are acquired into the pool (4 → 8 → 16 → 32). 128 tasks total. Each task is a novel composition drawn from the current pool.
- **Continual arm:** `Operational` field — indexed store (≤8 candidates), pool acquired once, novel pairs bound on the fly, compositions written back, costs emitted in instrument format.
- **Reference arm:** `EmptyStart` — store cleared before every task; re-acquires the entire current pool from scratch before answering.
- **Seeds:** 15 fresh seeds (101–115), disjoint from all prior gates.
- **Metric:** A = 1 − C_cont / C_base at matched accuracy, full cost (acquisition, retrieval, maintenance, storage, execution).
- **Decision rule:** PASS if lower 95% CI of A > 0. HOLD otherwise. No post-hoc rule changes.

## Result

```
A_128 = +0.85  [+0.84, +0.86]
break-even: immediate (task 1)
sign-flip p < 0.001
continual / empty ratio ≈ 1:6
```

Every seed positive. No CI overlap with zero.

## Why it flipped from G5b

G5b used a fixed 12-fact pool. The continual advantage (skip re-acquisition) was small relative to variance. G6's expanding pool makes empty-start re-pay acquisition on a growing base every task — that cost compounds linearly with pool size while continual pays once. The regime the theory predicts: compounding, not caching.

## Caveats (on the receipt)

- Same environment, not independent. G5b's independent reimplementation went negative on a fixed pool; G6 has not been independently re-run.
- Cost model is unit charges (candidate counts), not wall-clock CPU.
- EmptyStart discards a good store every task — inflates the baseline. A from-scratch learner that also retains state is a different, fairer reference and is untested.
- Not open-ended invention. Not learning-to-learn. Pool growth is exogenous.

## Receipt

`artifacts/G6_receipt.json`
