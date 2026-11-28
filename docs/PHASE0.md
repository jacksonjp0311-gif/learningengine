# Phase 0 — Instrument lock and baseline

**Status:** started (instrument pinned)

## Done

- Instrument pinned to `learning-amortization` tag `instrument-v1` = commit `70297af` (see `docs/INSTRUMENT.md`).
- Baseline reference recorded: PacketLM G59 residual is state carriage + evaluation slowdown (ρ), not recall quality. Best registered A = −0.52 (compositional), entire CI still negative.

## Remaining for Phase 0 close

- [ ] Confirm local reproduction of `case_study/packetlm/reproduce.py` against the pin produces the published G51–G57b numbers.
- [ ] Extract or re-emit a G59 cost log (if not already in the amortization repo) so the exact residual decomposition is machine-readable here.
- [ ] Write the first pre-registered prediction for the Phase 1 geometry **before** any measurement code that could affect results.

## Next

Phase 1: bounded hyperdimensional substrate under the Packet interface, with explicit active-set bounds, measured first on local scaling only.
