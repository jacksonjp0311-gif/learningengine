# G7 independent reimplementation

**Decision: PASS (matches original)**

Rewrote hash, overlap, and relevance-ops from the spec. No import of `learningengine`. Same seeds (9001–9015), same task count, same instrument pin `70297af`.

## Result

```
A_48 = +0.2415  [+0.2412, +0.2418]
```

Original was +0.2416 [+0.2413, +0.2419]. Sign, interval, and break-even match.

## What this confirms

The relevance discount is not an artifact of the original harness. An independent implementation of the same rule produces the same amortization under the pinned instrument.

## Still true

- Ops proxy, not wall-clock.
- Advantage is the overlap discount.
- Orthogonal novelty is not free.
