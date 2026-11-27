#!/usr/bin/env python3
"""CMB LAYERS Leg A run — per FROZEN prereg CMB_LAYERS_LEGA_PREREG_FROZEN_2026-11-25.md
(sha256 1b01383940c83da267be21c2663fc83a45dcc37dd041a3ca2c7e6d3ded705b9a).
Two-blackbody fit to the FIRAS monopole spectrum. No changes after freeze.
Authorized by David 2026-11-25 03:35 PST.
"""
import numpy as np
from scipy.optimize import least_squares

h, c, kB = 6.62607015e-34, 299792458.0, 1.380649e-23
DAT = '/home/hatch/workspace/cmb-layers/data/firas_monopole_spec_v1.txt'

rows = []
with open(DAT) as f:
    for line in f:
        if line.startswith('#') or not line.strip():
            continue
        p = line.split()
        rows.append((float(p[0]), float(p[1]), float(p[3])))
wn = np.array([r[0] for r in rows])            # cm^-1
Iobs = np.array([r[1] for r in rows])          # MJy/sr
sig = np.array([r[2] for r in rows]) / 1000.0  # kJy/sr -> MJy/sr
nu = wn * 100.0 * c                            # Hz
N = len(wn)

def Bnu(T):
    x = h * nu / (kB * T)
    return (2.0 * h * nu**3 / c**2) / np.expm1(x) / 1e-20  # MJy/sr

def chi2_of(model):
    return float(np.sum(((Iobs - model) / sig) ** 2))

def fit1(I):
    r = least_squares(lambda p: (Bnu(p[0]) - I) / sig, [2.725], bounds=([2.0], [3.5]))
    return r.x[0], float(np.sum(r.fun**2))

T2GRID = [0.5, 1, 1.5, 2, 2.5, 3, 4, 5, 7, 10, 15]
def fit2(I):
    best = None
    for t2_0 in T2GRID:
        for f0 in (0.05, 0.3):
            try:
                r = least_squares(
                    lambda p: ((1 - p[2]) * Bnu(p[0]) + p[2] * Bnu(p[1]) - I) / sig,
                    [2.725, t2_0, f0], bounds=([2.0, 0.3, 0.0], [3.5, 20.0, 0.9]))
                c2 = float(np.sum(r.fun**2))
                if best is None or c2 < best[1]:
                    best = (r.x, c2)
            except Exception:
                pass
    return best  # (params [T1, T2, f], chi2)

T1, c1 = fit1(Iobs)
p2, c2 = fit2(Iobs)
dchi2_data = c1 - c2
print(f"data: N={N}")
print(f"Model1: T={T1:.5f} K chi2={c1:.2f} (dof {N-1})")
print(f"Model2: T1={p2[0]:.5f} K T2={p2[1]:.4f} K f={p2[2]:.5f} chi2={c2:.2f} (dof {N-3})")
print(f"Delta-chi2 (data) = {dchi2_data:.3f}", flush=True)

rng = np.random.default_rng(20251125)
model1 = Bnu(T1)

def null_dists(nmc, correlated):
    if correlated:
        Q = np.exp(-np.abs(wn[:, None] - wn[None, :]) / 2.0)
        C = np.outer(sig, sig) * Q
        L = np.linalg.cholesky(C + 1e-18 * np.eye(N))
    out = []
    for i in range(nmc):
        if correlated:
            I = model1 + L @ rng.standard_normal(N)
        else:
            I = model1 + rng.standard_normal(N) * sig
        _, cc1 = fit1(I)
        _, cc2 = fit2(I)
        out.append(cc1 - cc2)
        if (i + 1) % 200 == 0:
            print(f"  MC {i+1}/{nmc} correlated={correlated}", flush=True)
    return np.array(out)

null_ind = null_dists(2000, False)
p997 = float(np.percentile(null_ind, 99.7))
p95 = float(np.percentile(null_ind, 95))
p50 = float(np.percentile(null_ind, 50))
print(f"null (independent, 2000): median={p50:.3f} p95={p95:.3f} p99.7={p997:.3f} max={null_ind.max():.3f}")
frac_ge = float(np.mean(null_ind >= dchi2_data))
print(f"fraction of nulls >= data Delta-chi2: {frac_ge:.4f}", flush=True)

null_cor = null_dists(500, True)
p997c = float(np.percentile(null_cor, 99.7))
print(f"null (correlated, 500): median={float(np.percentile(null_cor,50)):.3f} p99.7={p997c:.3f} max={null_cor.max():.3f}", flush=True)

verdict = "PASS" if (dchi2_data > p997 and p2[2] > 0) else "FAIL"
print(f"VERDICT (frozen terms): {verdict}")

# 95% upper limit on f vs T2 (profile): for each T2, fit T1,f; f95 where
# chi2(f) = chi2_min(T2) + 3.84 scanning f upward from the best fit.
def fit2_fixedT2(I, T2):
    best = None
    for f0 in (0.0, 0.05, 0.3):
        r = least_squares(lambda p: ((1 - p[1]) * Bnu(p[0]) + p[1] * Bnu(T2) - I) / sig,
                          [2.725, f0], bounds=([2.0, 0.0], [3.5, 0.9]))
        cc = float(np.sum(r.fun**2))
        if best is None or cc < best[1]:
            best = (r.x, cc)
    return best

limits = []
for T2 in [0.5, 1, 1.5, 2, 2.5, 3, 4, 5, 7, 10, 15, 20]:
    (pp, ccmin) = fit2_fixedT2(Iobs, T2)
    fbest = pp[1]
    f95v = None
    for f in np.linspace(fbest, 0.9, 200):
        r = least_squares(lambda p: ((1 - f) * Bnu(p[0]) + f * Bnu(T2) - Iobs) / sig,
                          [pp[0]], bounds=([2.0], [3.5]))
        if float(np.sum(r.fun**2)) >= ccmin + 3.84:
            f95v = float(f); break
    limits.append((T2, float(fbest), f95v))
    print(f"  T2={T2:>5}: f_best={fbest:.4f} f95={f95v}")

with open('/home/hatch/workspace/cmb-layers/CMB_LAYERS_LEGA_RESULTS_2026-11-25.txt', 'w') as f:
    f.write(f"Model1: T={T1:.5f} K chi2={c1:.2f} (dof {N-1})\n")
    f.write(f"Model2: T1={p2[0]:.5f} K T2={p2[1]:.4f} K f={p2[2]:.5f} chi2={c2:.2f} (dof {N-3})\n")
    f.write(f"Delta-chi2 data = {dchi2_data:.3f}\n")
    f.write(f"null independent (2000): median={p50:.3f} p95={p95:.3f} p99.7={p997:.3f} max={null_ind.max():.3f} frac>=data {frac_ge:.4f}\n")
    f.write(f"null correlated (500): p99.7={p997c:.3f} max={null_cor.max():.3f}\n")
    f.write(f"VERDICT: {verdict}\n")
    f.write("f95 limits (T2, f_best, f95):\n")
    for T2, fb, f95v in limits:
        f.write(f"  {T2} {fb:.4f} {f95v}\n")
np.save('/home/hatch/workspace/cmb-layers/lega_null_ind.npy', null_ind)
np.save('/home/hatch/workspace/cmb-layers/lega_null_cor.npy', null_cor)
print("done")
