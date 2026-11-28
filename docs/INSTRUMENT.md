# Instrument Pin

**Phase 0 — locked**

The measurement instrument is external and must not be modified by this repo.

| Item | Value |
|------|-------|
| Repository | `jacksonjp0311-gif/learning-amortization` |
| Tag | `instrument-v1` |
| Commit | `70297af` |
| Core modules frozen since | `metric.py`, `stats.py`, `transfer.py`, `__main__.py` |
| PacketLM G59 source | branch `g44-canonical-engine`, instrument recomputed against this pin |

## Reproduce baseline

```bash
git clone https://github.com/jacksonjp0311-gif/learning-amortization
cd learning-amortization
git checkout instrument-v1   # or 70297af
pip install -e ".[test]"
python case_study/packetlm/reproduce.py
```

This recomputes the published G51–G57b numbers. G59 numbers live in PacketLM `docs/G59.md` and are the current residual (best A = −0.52 on compositional, entire CI negative).

## Contract for LearningEngine

- All registered runs emit a cost log in the format expected by `python -m amortization`.
- Accuracy target, seeds, curricula, and decision rules are declared before the run.
- Builder and verifier remain separate.
- This repo does not vendor or fork the instrument; it only pins and consumes it.

Any change to the instrument requires a new tag and a new pre-registration. The current pin stays fixed for the first LearningEngine gates.
