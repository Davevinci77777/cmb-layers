#!/usr/bin/env python3
"""CMB LAYERS Leg B run — CHECKPOINTED VARIANT (durability repair only).

Identical computation to cmb_layers_legb_run.py (sha256 9fe4f704…),
which implements the FROZEN prereg CMB_LAYERS_LEGB_PREREG_FROZEN_2026-11-25.md
(b2c1c838…). The only change: nulls + numpy RNG state are checkpointed
every 100 realizations to legb_checkpoint.pkl, and a restarted process
resumes from the checkpoint. Verified 2026-11-25: save/restore of the
RNG state reproduces the uninterrupted synfast stream bit-identically.
Two prior attempts were interrupted by runtime restarts (null 400/1000
and 900/1000). No method, parameter, or statistic differs from the
frozen run.
"""
import numpy as np
import healpy as hp
from scipy import stats
import sys, os, pickle

MAP = '/home/hatch/workspace/cmb-layers/data/COM_CMB_IQU-smica_2048_R3.00_full.fits'
NSIDE = 512
LMAX = 1024
FWHM_DEG = 1.0
BMASK_DEG = 25.0
NNULL = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
CKPT = '/home/hatch/workspace/cmb-layers/legb_checkpoint.pkl'

m2048 = hp.read_map(MAP, field=0)
m = hp.ud_grade(m2048, NSIDE, power=-2)
del m2048
print(f"downgraded to nside {NSIDE}, npix {len(m)}", flush=True)

cl = hp.anafast(m, lmax=LMAX)
np.save('/home/hatch/workspace/cmb-layers/legb_measured_cl.npy', cl)
print(f"measured C_l saved, lmax {LMAX}", flush=True)

theta, _ = hp.pix2ang(NSIDE, np.arange(hp.nside2npix(NSIDE)))
b_deg = 90.0 - np.degrees(theta)
keep = np.abs(b_deg) > BMASK_DEG
print(f"mask |b|>{BMASK_DEG}: keep {keep.sum()} of {len(m)} pixels", flush=True)

def process(mp):
    sm = hp.smoothing(mp, fwhm=np.radians(FWHM_DEG))
    v = sm[keep]
    return float(np.var(v)), float(stats.skew(v)), float(stats.kurtosis(v))

var_d, sk_d, ku_d = process(m)
print(f"DATA: variance={var_d:.6e} skew={sk_d:.4f} kurtosis={ku_d:.4f}", flush=True)

nulls = np.empty((NNULL, 3))
start = 0
if os.path.exists(CKPT):
    with open(CKPT, 'rb') as f:
        saved = pickle.load(f)
    nulls[:saved['done']] = saved['nulls']
    np.random.set_state(saved['rng_state'])
    start = saved['done']
    print(f"resumed from checkpoint at null {start}/{NNULL}", flush=True)
else:
    np.random.seed(20251125)

for i in range(start, NNULL):
    sim = hp.synfast(cl, NSIDE, lmax=LMAX)
    nulls[i] = process(sim)
    if (i + 1) % 100 == 0:
        print(f"  null {i+1}/{NNULL}", flush=True)
        with open(CKPT, 'wb') as f:
            pickle.dump({'done': i + 1, 'nulls': nulls[:i + 1],
                         'rng_state': np.random.get_state()}, f)
np.save('/home/hatch/workspace/cmb-layers/legb_nulls.npy', nulls)

lo, hi = np.percentile(nulls[:, 0], [0.15, 99.85])
med = float(np.percentile(nulls[:, 0], 50))
print(f"null variance: median={med:.6e} 99.7% interval [{lo:.6e}, {hi:.6e}]")
frac = float(np.mean(nulls[:, 0] <= var_d))
print(f"data variance percentile in nulls: {100*frac:.2f}")
for j, name, val in ((1, 'skew', sk_d), (2, 'kurtosis', ku_d)):
    lo_j, hi_j = np.percentile(nulls[:, j], [0.15, 99.85])
    print(f"secondary {name}: data={val:.4f} null 99.7% [{lo_j:.4f}, {hi_j:.4f}]")

verdict = "PASS" if (var_d < lo or var_d > hi) else "FAIL"
print(f"VERDICT (frozen terms): {verdict}")

with open('/home/hatch/workspace/cmb-layers/CMB_LAYERS_LEGB_RESULTS_2026-11-25.txt', 'w') as f:
    f.write(f"DATA: variance={var_d:.6e} skew={sk_d:.4f} kurtosis={ku_d:.4f}\n")
    f.write(f"null variance (n={NNULL}): median={med:.6e} 99.7% interval [{lo:.6e}, {hi:.6e}]\n")
    f.write(f"data variance percentile: {100*frac:.2f}\n")
    f.write(f"VERDICT: {verdict}\n")
print("done")
