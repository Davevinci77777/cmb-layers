# CMB LAYERS — Leg B PRE-REGISTRATION — FROZEN 2026-11-25 (before any map statistic is computed)

Authorized by David 2026-11-25 03:35 PST. Frozen by Athena under
his standing rule (runs cost nothing; Athena freezes
pre-registrations herself and runs them). This freeze takes the
draft `CMB_LAYERS_LEGB_PREREG_DRAFT_2026-11-25.md` verbatim from
"## Census-challenge pass" onward; only this header is new. The
data file's hash was recorded in the draft before freezing.

## Census-challenge pass (recorded before freezing, per AGENTS.md)

Method census for "structure underneath the first layer" in map
space: Leg B tests whether the Planck temperature map's spatial
structure is consistent with a Gaussian single-surface sky.
Families NOT in Leg B's census, named so the verdict's scope is
honest:
- Matched-circle searches (Penrose CCC): pairs of circles with
  matching temperature patterns — the most direct "previous layer"
  signature in the literature; heavier machinery, separate spec.
- Minkowski functionals / Betti numbers (topology): richer shape
  statistics than variance; a natural Leg B2.
- Frequency-map differencing: a spectrally distinct layer would
  leave frequency-dependent residuals across Planck's nine bands.
- Polarization (E/B): a layer could show differently in
  polarization; untouched here.
- Needlet/wavelet non-Gaussianity: scale-localized structure tests.
Disposition: Leg B runs the variance statistic first (simplest,
cleanest null). A Leg B null bounds anomalous map structure in
this statistic only; it does not close the other families.

## Claim under test

C1: The Planck SMICA temperature map contains spatial structure
beyond what a Gaussian single-surface sky with the same power
spectrum produces — the form a "layer underneath" would have to
take in map space.
Null: the map's structure is consistent with Gaussian realizations
of its own measured spectrum.

## Data (fixed)

- `data/COM_CMB_IQU-smica_2048_R3.00_full.fits` (Planck PR3 SMICA,
  IRSA), field 0 (I_STOKES; verified on disk 2026-11-25: nside 2048,
  50,331,648 pixels, std 108 microK — file units K_CMB, statistic is
  unit-consistent since nulls derive from the same map's spectrum).
  sha256 60952c645eb33d151905ddf5837477e15ca02a3261feca4ceca3c3feece4f9ac.
- Processing (fixed): downgrade to nside 512 (healpy ud_grade,
  power=-2); smooth with 1-degree FWHM Gaussian (healpy smoothing);
  mask |b| <= 25 degrees (Galactic latitude from healpy pix2ang
  in Galactic coordinates) — mask defined here, not fetched.
- Null spectrum: C_l from healpy anafast of the downgraded,
  unsmoothed, unmasked map (lmax 1024), labeled as the choice.

## Method (fixed)

- Primary statistic: variance of the masked, smoothed map.
- Nulls: 1000 synfast realizations from the measured C_l (seed
  20251125), each smoothed and masked identically; variance
  computed the same way.
- Secondary (reported, not verdict-bearing): skewness and
  kurtosis of the masked, smoothed map vs the same nulls.

## Pass / fail (fixed in advance)

PASS (anomalous structure): the data variance lies outside the
99.7% interval of the null distribution.
FAIL: otherwise. Reported regardless: the data variance, the null
percentiles, the secondary statistics with their null percentiles.

## Explicit non-claims

- A PASS names anomalous structure in this statistic; it does not
  establish a layer, a cycle, or any origin.
- A FAIL bounds this statistic only. Circles, topology, frequency
  differencing, and polarization remain open families.
- The known low-variance tendency of the Planck map is part of
  what this test measures; whatever the frozen procedure returns
  is reported as measured, with no re-tuning of mask, smoothing,
  or statistic after seeing the result.
