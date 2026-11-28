# LearningEngine

Successor direction from PacketLM after G59 (HOLD, best A = −0.52).

## Purpose

Test whether a system can get cheaper at learning as it learns.

Amortization is measured as:

\[ A = 1 - \frac{C_{\rm cont}}{C_{\rm base}} \]

where \(C_{\rm cont}\) is the full cost of a continual learner and \(C_{\rm base}\) is the cost of a reference learner starting empty, both at matched accuracy. \(A > 0\) means prior learning paid for later learning.

The measurement instrument is pinned from the separate `learning-amortization` repository. This repo holds the engine under test.

## Goal

Positive learning amortization (A > 0, lower CI > 0) under the pinned instrument, with independent verification. Full details and phases: [docs/ROADMAP.md](docs/ROADMAP.md).

## Status

- PacketLM G59 (partitioned binary packets): HOLD. Entire CI on compositional curriculum still negative. Residual cost is state carriage + evaluation slowdown (\(\rho\)), not recall quality.
- Switch rule triggered: stop optimizing the current representation; evaluate an alternative mathematical substrate under the same instrument.

## Direction

Hyperdimensional / high-dimensional binary codes with explicit bounds on active memory (exemplars, clusters, or working set). Goal is to keep state-carriage and per-evaluation cost from growing with library size while preserving the selective activation and receipt discipline of the prior engine.

## Claim boundaries

This is a research instrument, not a general intelligence system. Every keep is gated. Every registered run leaves a receipt. Failures are retained. Predictions and decision rules are pre-registered before a run. Independent verification is required for any claim of positive amortization.

## Run

```bash
git clone https://github.com/jacksonjp0311-gif/learningengine
cd learningengine
python -c "from learningengine import Packet, hash_to_bits; print(hash_to_bits('seed packet'))"
```

(Implementation of the new geometry is the next step.)

Local-first. Evidence-gated. The center is the measurement.
