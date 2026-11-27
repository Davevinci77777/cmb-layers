# CMB LAYERS — Leg B REPORT — 2026-11-25

**Verdict (frozen terms): FAIL — no anomalous map structure detected
in the variance statistic.**

## Execution

- The frozen run code `cmb_layers_legb_run.py` (9fe4f704…) was
  interrupted twice by runtime restarts (null 400/1000, then
  900/1000). The completed run used the checkpointed variant
  `cmb_layers_legb_run_ckpt.py` (e02a078e…): identical computation,
  with nulls + RNG state checkpointed every 100 realizations.
  Verified before use: RNG save/restore reproduces the
  uninterrupted synfast stream bit-identically. Exit code 0; the
  only warnings in any log are healpy deprecation notices for the
  `verbose` argument (cosmetic; the checkpointed variant dropped
  the argument).
- Data: `data/COM_CMB_IQU-smica_2048_R3.00_full.fits` (Planck PR3
  SMICA, IRSA; sha256 60952c64…), field 0, downgraded to nside 512,
  smoothed 1-degree FWHM, masked |b| <= 25 degrees (1,816,576 of
  3,145,728 pixels kept).
- Generated: `CMB_LAYERS_LEGB_RESULTS_2026-11-25.txt` (a4d4918a…),
  `legb_nulls.npy` (ee82bb64…), `legb_measured_cl.npy`
  (e2949933…), runlogs for all three attempts kept.
- Parameters as frozen in `CMB_LAYERS_LEGB_PREREG_FROZEN_2026-11-25.md`
  (b2c1c838…): primary statistic = variance of the masked, smoothed
  map; 1000 synfast nulls from the map's own measured C_l, seed
  20251125; PASS iff the data variance lies outside the 99.7% null
  interval.

## Mathematics

- Data variance: 1.075938e-06 K^2. Nulls (1000): median
  1.154798e-06, 99.7% interval [1.000524e-06, 1.398773e-06]. The
  data sits at the 9.10th percentile of the nulls — low, inside
  the interval. (The 3-null smoke test had shown the data below
  all 3 nulls; the full sample widens the interval and places the
  data at the 9th percentile. The full-sample numbers are the
  verdict-bearing ones.)
- Secondary statistics (reported, not verdict-bearing): skewness
  data -0.0406 vs null 99.7% [-0.1351, 0.1389]; kurtosis data
  -0.0397 vs null 99.7% [-0.1708, 0.2459]. Both inside.
- The low-side placement (9th percentile) is the known
  low-variance tendency of the Planck map, measured here under
  this processing; at the frozen 99.7% bar it is not anomalous.

## Theory

- The map-level form of David's layered-CMB hypothesis — spatial
  structure beyond a Gaussian single-surface sky — is NOT detected
  in the variance statistic. Together with Leg A, both tested
  forms of the layered hypothesis (spectral and map-structure)
  return nulls at their frozen bars.
- Scope, per the prereg's non-claims: this bounds the variance
  statistic (plus skewness/kurtosis as secondaries) only. Matched
  circles, topology (Minkowski functionals), frequency-map
  differencing, and polarization remain open families, named in
  the census-challenge and untouched by this verdict.
- Nothing was re-tuned after seeing the result: mask, smoothing,
  statistic, and bar were frozen before the run.
