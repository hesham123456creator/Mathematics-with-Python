#!/usr/bin/env python3
"""Numerical checks for Hegazy et al. (2019), Lemma 4.2.

The paper's inequality (23) uses the sharp constants 3 and (e^4-16)/12.
This script checks the derivative signs and the equivalent R(x)-bounds on
finite grids only; it does not prove the global assertions.
"""
from pathlib import Path
import numpy as np
import mpmath as mp
import matplotlib.pyplot as plt
from scipy.special import digamma, polygamma

OUT = Path(__file__).resolve().parent
C_LOWER = 3.0
C_UPPER = (np.exp(4.0) - 16.0) / 12.0

def g(x):
    return digamma((x + 3) / 2) - digamma((x + 2) / 2)  # G(x+2)

def R(x):
    q = x*x + 2*x + 4/3
    return np.expm1(2*g(x))*q - 2*x

def Rp(x):
    q = x*x + 2*x + 4/3
    gp = 0.5*polygamma(1, (x+3)/2) - 0.5*polygamma(1, (x+2)/2)
    return 2*((q*gp + x + 1)*np.exp(2*g(x))) - 2*x - 4

def Rpp(x):
    q = x*x + 2*x + 4/3
    gp = 0.5*polygamma(1, (x+3)/2) - 0.5*polygamma(1, (x+2)/2)
    gpp = 0.25*polygamma(2, (x+3)/2) - 0.25*polygamma(2, (x+2)/2)
    A = q*gp + x + 1
    Aprime = (2*x + 2)*gp + q*gpp + 1
    return 2*np.exp(2*g(x))*(Aprime + 2*A*gp) - 2

# Derivative checks on a finite subset of (-1, infinity).
x_all = np.linspace(-0.99, 50.0, 6000)
r_all, rp_all, rpp_all = R(x_all), Rp(x_all), Rpp(x_all)
assert np.all(np.isfinite(r_all)) and np.all(np.isfinite(rp_all)) and np.all(np.isfinite(rpp_all))
assert np.max(rp_all) < 0, f"R' sign check failed: max={np.max(rp_all)}"
assert np.min(rpp_all) > 0, f"R'' sign check failed: min={np.min(rpp_all)}"

# Inequality (23) is equivalent to 3 < R(x) < (e^4-16)/12 for x>0.
x_pos = np.linspace(1e-6, 50.0, 6000)
r_pos = R(x_pos)
lower_margin = r_pos - C_LOWER
upper_margin = C_UPPER - r_pos
assert np.min(lower_margin) > 0, f"Lower inequality check failed: {np.min(lower_margin)}"
assert np.min(upper_margin) > 0, f"Upper inequality check failed: {np.min(upper_margin)}"

mp.mp.dps = 70
def gm(t):
    return mp.digamma((t+3)/2) - mp.digamma((t+2)/2)
def rm(t):
    return (mp.exp(2*gm(t))-1)*(t*t+2*t+mp.mpf(4)/3)-2*t
c_mp = (mp.e**4 - 16)/12

lines = [
    "LEMMA 4.2 — NUMERICAL VERIFICATION",
    "Source: Hegazy et al. (2019), Lemma 4.2, printed pp. 128–130.",
    "Equation (23) upper constant: (e^4 - 16)/12 (not e^-1).",
    f"Numerical value of upper constant: {C_UPPER:.15f}",
    "",
    "Derivative checks: 6000 equally spaced points on [-0.99, 50]",
    f"max R'(x) = {np.max(rp_all):.12e} (must be < 0): PASS",
    f"min R''(x) = {np.min(rpp_all):.12e} (must be > 0): PASS",
    "",
    "Equivalent inequality (23) checks: 6000 points on [1e-6, 50]",
    f"min (R(x)-3) = {np.min(lower_margin):.12e} (must be > 0): PASS",
    f"min ((e^4-16)/12-R(x)) = {np.min(upper_margin):.12e} (must be > 0): PASS",
    "",
    "High-precision spot checks:",
]
for z in ("-0.9", "0", "0.5", "1", "2", "5", "10", "25", "50"):
    t = mp.mpf(z)
    lines.append(f"x={z:>5}: R(x)={mp.nstr(rm(t), 22)}")
lines += [
    "",
    f"(e^4-16)/12 = {mp.nstr(c_mp, 25)} = R(0) (upper endpoint sharpness)",
    "R(x) tends numerically toward 3 as x increases (lower endpoint sharpness).",
    "",
    "LIMITATION: finite-grid checks are numerical evidence, not a proof of the global",
    "derivative signs or inequality for every x in the stated domains. The endpoint",
    "limits support sharpness but do not replace their analytical derivation.",
]
result_text = "\n".join(lines) + "\n"
(OUT / "lemma_4_2_verification_results.txt").write_text(result_text, encoding="utf-8")
print(result_text)

fig, axes = plt.subplots(3, 1, figsize=(9, 10), sharex=True)
axes[0].plot(x_all, r_all, label="R(x)")
axes[0].axhline(C_LOWER, linestyle="--", linewidth=1, label="3")
axes[0].axhline(C_UPPER, linestyle=":", linewidth=1.2, label="(e^4−16)/12")
axes[0].set_ylabel("R(x)")
axes[0].set_title("Hegazy et al. (2019), Lemma 4.2 — numerical checks")
axes[0].legend()
axes[1].plot(x_all, rp_all)
axes[1].axhline(0, linewidth=0.8)
axes[1].set_ylabel("R′(x)")
axes[2].plot(x_all, rpp_all)
axes[2].axhline(0, linewidth=0.8)
axes[2].set_ylabel("R″(x)")
axes[2].set_xlabel("x")
for ax in axes:
    ax.grid(True, which="both", alpha=0.3)
fig.tight_layout()
fig.savefig(OUT / "lemma_4_2_R_derivatives.png", dpi=220)
print(f"Saved graph: {OUT / 'lemma_4_2_R_derivatives.png'}")
