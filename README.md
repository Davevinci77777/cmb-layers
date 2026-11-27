# CMB Layers — layered microwave-background tests
Author: David Frank Hall (Davevinci). Published 2026-11-26 at the author's direction.

Hypothesis (author's): the microwave background's redshift has layers; the ~13.6 Gyr reading is the layer we see.
- Leg A (spectral): FAIL — no second blackbody layer at FIRAS sensitivity; f ≤ 0.45% (95%, grid-limited) at every T2 in 0.5–20 K.
- Leg B (map structure): FAIL — data variance at the 9.10th percentile of 1000 Gaussian nulls, inside the 99.7% interval.
Both tested forms return nulls; matched circles/topology/frequency differencing/polarization remain open families.
Data: FIRAS monopole spectrum included (`data/firas_monopole_spec_v1.txt`). The Planck SMICA map (1.9 GB) exceeds GitHub file limits and is referenced by SHA-256 (`data/PLANCK_SMICA_FITS.sha256`); retrieve `COM_CMB_IQU-smica_2048_R3.00_full.fits` from the Planck Legacy Archive and verify against the hash.
Environment: Python with healpy 1.20.1, astropy 8.0.3 (see run scripts).
