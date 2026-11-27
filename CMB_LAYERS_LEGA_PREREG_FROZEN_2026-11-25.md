# CMB LAYERS — Leg A PRE-REGISTRATION — FROZEN 2026-11-25 (before any fit)

Authorized by David 2026-11-25 03:35 PST ("anywhere you can get data
from the microwave background and see if we can see through the
layers. We can just go ahead and block out the first layer just go
ahead and look underneath it."). Frozen by Athena under his standing
rule (runs cost nothing; Athena freezes pre-registrations herself
and runs them). This freeze takes the draft
`CMB_LAYERS_LEGA_PREREG_DRAFT_2026-11-25.md` verbatim from
"## Census-challenge pass" onward; only this header is new.

## Census-challenge pass (recorded before freezing, per AGENTS.md)

Method census for "does the CMB have layers": Leg A tests the
spectral form — a layer at a different redshift is a blackbody at a
different temperature today, and a sum of two blackbodies at different
temperatures is not a blackbody. Families NOT in Leg A's census, named
so the verdict's scope is honest:
- mu/y spectral-distortion formalism (the standard parametrization of
  exactly this kind of departure; a two-blackbody mixture projects
  onto distortion-like shapes — Leg A fits the mixture directly
  instead, which is David's form of the question).
- Map-level residual searches (Leg B, separate spec): structure in
  the Planck temperature map beyond the single-surface model.
- Matched-circle searches (Penrose CCC family): spatial signatures
  of a previous aeon; different observable, different null.
- Polarization layers: a second layer could in principle show
  differently in E/B modes; not touched here.
- Frequency-map differencing: Planck's nine frequency maps weight
  components differently; a spectrally distinct layer would leave
  frequency-dependent residuals.
Disposition: Leg A runs first (cheapest, sharpest null). A Leg A null
closes only the spectral form at FIRAS sensitivity; it does not close
Leg B or the other families.

## Claim under test

C1: The FIRAS CMB monopole spectrum contains a second blackbody
component — a layer at a temperature different from the main
2.725 K component — at a level FIRAS can detect.
Null: the spectrum is a single blackbody within the published
uncertainties (no second spectral layer at FIRAS sensitivity).

## Data (fixed)

`data/firas_monopole_spec_v1.txt` (NASA LAMBDA; Fixsen et al. 1996
Table 4; sha256 df793c3dca09ebfa7dbc5aa0ec1951daa8884431bc30eff28a710d7516cf50fa).
43 points: wavenumber (cm^-1), monopole intensity (MJy/sr),
residual vs 2.725 K blackbody (kJy/sr), 1-sigma (kJy/sr),
modeled Galaxy spectrum (kJy/sr). Fit uses columns 1, 2, 4
(intensity in MJy/sr; sigma converted kJy→MJy). Stated limitations,
carried openly: wavenumbers are rounded in the table; no full
frequency-frequency covariance is published with the table
(Fixsen et al. approximate C = sigma sigma' Q(|nu-nu'|)); the null
Monte Carlo therefore runs in two variants — independent errors,
and a correlated variant with Q = exp(-|nu-nu'|/2 cm^-1) as a
robustness check (labeled a choice, not the published Q).

## Method (fixed)

- Model 1 (null): I(nu) = B_nu(T), T free in [2.0, 3.5] K.
- Model 2 (layer): I(nu) = (1-f) B_nu(T1) + f B_nu(T2), T1 in
  [2.0, 3.5] K, T2 in [0.3, 20] K, f in [0, 0.9]. B_nu is the Planck
  function in MJy/sr at the table wavenumbers.
- Fit by least squares (scipy least_squares, multi-start over a
  fixed T2 grid: 0.5, 1, 1.5, 2, 2.5, 3, 4, 5, 7, 10, 15 K; best
  chi2 kept). Statistic: Delta-chi2 = chi2_1 - chi2_2.
- Null distribution: 2000 Monte Carlo spectra simulated from the
  best-fit Model 1 with the published sigmas (independent variant;
  500 for the correlated variant), each fit with both models by the
  identical procedure. Seed fixed: 20251125.

## Pass / fail (fixed in advance)

PASS (second spectral layer detected): Delta-chi2 on the real data
exceeds the 99.7th percentile of the independent-errors null
distribution, AND the fitted f > 0 with T2 inside its range.
FAIL (no detection): otherwise. Reported regardless: both fits'
parameters and chi2, the null percentiles, and — on FAIL — the
95% upper limit on f as a function of T2 (from the fit profile),
so the null is a measured bound, not a shrug.

## Explicit non-claims

- A PASS names a (f, T2) region; it does not establish David's cycle
  or any specific layer origin.
- A FAIL bounds spectral layers at FIRAS sensitivity only. A layer
  at exactly 2.725 K is invisible to this test by construction.
  Map-level layers (Leg B) are untouched by this verdict.
- No changing the model to manufacture a detection; the fit grids
  and thresholds above are frozen.
