# CMB LAYERS — Leg A REPORT — 2026-11-25

**Verdict (frozen terms): FAIL — no second spectral layer detected
in the FIRAS monopole spectrum.**

## Execution

- Code `cmb_layers_lega_run.py` (sha256 012e8e9c…) ran to completion,
  exit code 0, no warnings, no errors. First attempt was interrupted
  by a runtime restart after the independent nulls completed; the
  restart (deterministic, seed 20251125) reproduced the data lines
  and the independent-null percentiles exactly, then completed the
  correlated nulls and the limits. Both runlogs kept
  (`cmb_layers_lega_runlog_2026-11-25.txt`,
  `cmb_layers_lega_runlog_2026-11-25_restart.txt`).
- Data: `data/firas_monopole_spec_v1.txt` (NASA LAMBDA, Fixsen et
  al. 1996 Table 4; sha256 df793c3d…), 43 points.
- Generated: `CMB_LAYERS_LEGA_RESULTS_2026-11-25.txt` (8e19b600…),
  `lega_null_ind.npy` (1a9bb1aa…), `lega_null_cor.npy` (f5420f2b…).
- Parameters as frozen in `CMB_LAYERS_LEGA_PREREG_FROZEN_2026-11-25.md`
  (1b013839…): Model 1 T in [2.0, 3.5] K; Model 2 (1-f)B(T1)+fB(T2),
  T1 in [2.0, 3.5], T2 in [0.3, 20], f in [0, 0.9], 11-point T2
  multi-start; 2000 independent-error nulls + 500 correlated
  (Q = exp(-|dnu|/2 cm^-1), labeled a choice).

## Mathematics

- Model 1 (single blackbody): T = 2.72502 K, chi2 = 45.10 (42 dof).
- Model 2 (two blackbodies): best fit converges to T2 = T1 =
  2.725 K — the degenerate point, where the second component is
  indistinguishable from the first; chi2 = 45.10 (40 dof).
- Delta-chi2 (data) = -0.000. Independent nulls (2000): median
  0.000, p95 3.967, p99.7 10.917, max 13.408; 98.10% of nulls are
  >= the data value — the data sits at the bottom of the null
  distribution, nowhere near the 99.7th-percentile bar. Correlated
  nulls (500): p99.7 = 65.248 (correlated errors widen the null,
  as expected; verdict unchanged).
- Upper limits: at every T2 on the grid (0.5–20 K), f_best = 0 and
  the 95% limit came out at the profile scan's first step,
  f95 <= 0.0045 (0.45%). The identical value across T2 is the scan
  grid (0.9/199), not the data: even a 0.45% admixture of a second
  blackbody at any tested temperature already exceeds
  chi2_min + 3.84. The measured bound is therefore f < 0.45% at
  95% across the grid, with the true limits at or below that; a
  finer scan would tighten them. Near T2 = 2.725 K the bound
  weakens toward the degenerate point (invisible by construction,
  per the prereg's non-claim).

## Theory

- The spectral form of David's layered-CMB hypothesis — a second
  layer at a different temperature contributing measurably to the
  monopole spectrum — is NOT detected at FIRAS sensitivity. Any
  second spectral layer contributes less than ~0.45% of the
  monopole intensity at every tested temperature (0.5–20 K).
- This closes only the spectral form. It says nothing about
  map-level layers (Leg B, still running), matched circles,
  topology, frequency differencing, or polarization — all named
  in the census-challenge and untouched by this verdict.
- Nothing in the theory was changed to make the simulator happy;
  the model, grids, and threshold were frozen before the fit.
