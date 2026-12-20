# TruthEngine (`v0.2` slice)

Evidence-first comparison and viewing utilities for `EnergySimulator` TruthReport JSON exports.

> TruthEngine provides evidence, not conclusions. Human judgment stays in the loop.

## What's in This Repo Right Now
- `compare_truthreports.py` — CLI diff script that compares two TruthReport JSON exports and writes a comparison payload.
- `truthreport_comparison.json` — Sample comparison fixture (`TE-CMP-0038-VS-0076`, Run #38 vs. Run #76).
- `truthengine_v02.html` — Zero-dependency browser viewer for single-run measurements and comparison deltas.

## Quick Start
1. Generate or place two TruthReport JSON files locally (raw simulation runs are not tracked here by default).
2. Run the diff:
   ```bash
   python compare_truthreports.py run_a.json run_b.json truthreport_comparison.json
