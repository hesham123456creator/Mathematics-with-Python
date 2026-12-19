"""Numerical verification for Hegazy et al. (2019), Lemma 4.3.

The analytical monotonicity argument uses the convexity of R established
in Lemma 4.2. This script performs finite-grid numerical checks only.
It does not prove the global inequalities.
"""

from pathlib import Path

import numpy as np
import mpmath as mp
import matplotlib.pyplot as plt
from scipy.special import digamma, polygamma


OUT = Path(__file__).resolve().parent

A = (7.0 * np.exp(10.0 / 3.0) - np.exp(4.0)) / 12.0
B = 12.0


def g(x):
    """G(x+2)."""
    return digamma((x + 3.0) / 2.0) - digamma((x + 2.0) / 2.0)


def q(x):
    return x*x + 2.0*x + 4.0/3.0


def R(x):
    return np.expm1(2.0*g(x))*q(x) - 2.0*x


def f(x):
    """Auxiliary function f(x) = R(x+2) - R(x)."""
    return R(x + 2.0) - R(x)


# ------------------------------------------------------------
# Finite-grid numerical checks
# ------------------------------------------------------------

x = np.linspace(0.0, 50.0, 6000)
fx = f(x)

assert np.all(np.isfinite(fx)), "Non-finite values detected in f(x)."

# The source's analytical result is a - 12 <= f(x) < 0.
lower_constant = A - B

lower_margin = fx - lower_constant
upper_margin = -fx

assert np.min(lower_margin) >= -1e-10, (
    f"Lower bound check failed: {np.min(lower_margin)}"
)
assert np.min(upper_margin) > 0.0, (
    f"Upper bound check failed: {np.min(upper_margin)}"
)

# Numerical monotonicity check.
increments = np.diff(fx)
assert np.min(increments) >= -1e-10, (
    f"Monotonicity check failed: {np.min(increments)}"
)


# ------------------------------------------------------------
# High-precision endpoint and identity checks
# ------------------------------------------------------------

mp.mp.dps = 70


def gm(t):
    """High-precision G(t+2)."""
    return mp.digamma((t + 3) / 2) - mp.digamma((t + 2) / 2)


def rm(t):
    """High-precision R(t)."""
    return (
        (mp.exp(2 * gm(t)) - 1)
        * (t*t + 2*t + mp.mpf(4)/3)
        - 2*t
    )


a_mp = (7 * mp.exp(mp.mpf(10)/3) - mp.exp(4)) / 12
b_mp = mp.mpf(12)

R0 = rm(mp.mpf(0))
R2 = rm(mp.mpf(2))
f0 = R2 - R0

# Exact endpoint values from G(2) and G(4).
G2_exact = 2 - 2 * mp.log(2)
G4_exact = mp.mpf(5)/3 - 2 * mp.log(2)

assert mp.almosteq(gm(0), G2_exact)
assert mp.almosteq(gm(2), G4_exact)

assert mp.almosteq(R0, (mp.exp(4) - 16) / 12)
assert mp.almosteq(
    R2,
    (7 * mp.exp(mp.mpf(10)/3) - 160) / 12
)
assert mp.almosteq(f0, a_mp - 12)

# Verify the algebraic expression appearing in the proof.
def Hm(t):
    return (
        mp.exp(2 * gm(t))
        * (
            (t*t + 6*t + mp.mpf(28)/3)
            * mp.exp(-4 / ((t+2)*(t+3)))
            - (t*t + 2*t + mp.mpf(4)/3)
        )
        - 4*t
        - 12
    )

identity_error = abs(Hm(mp.mpf("0.7")) - (rm(mp.mpf("2.7")) - rm(mp.mpf("0.7"))))

assert identity_error < mp.mpf("1e-60")


# ------------------------------------------------------------
# Verification record
# ------------------------------------------------------------

# ------------------------------------------------------------
# Direct numerical verification of the logarithmic inequality
# ------------------------------------------------------------

D_values = (
    (x**2 + 6*x + 28/3)
    * np.exp(-4 / ((x + 2)*(x + 3)))
    - (x**2 + 2*x + 4/3)
)

lower_numerator = 4*x + A
upper_numerator = 4*x + B

assert np.all(D_values > 0.0)
assert np.all(lower_numerator > 0.0)
assert np.all(upper_numerator > 0.0)

lower_log = 0.5 * np.log(lower_numerator / D_values)
upper_log = 0.5 * np.log(upper_numerator / D_values)

g_values = g(x)

lower_log_margin = g_values - lower_log
upper_log_margin = upper_log - g_values

assert np.min(lower_log_margin) >= -1e-10
assert np.min(upper_log_margin) > 0.0


lines = [
    "HEGAZY ET AL. (2019), LEMMA 4.3 — NUMERICAL VERIFICATION",
    "Source: Journal of Computational Analysis and Applications,",
    "Vol. 27, No. 1 (2019), Lemma 4.3, printed p. 131.",
    "",
    "Auxiliary function:",
    "f(x) = R(x+2) - R(x), x >= 0.",
    "",
    "Analytical argument in the paper:",
    "R is convex by Lemma 4.2, hence f is increasing.",
    "Also lim R(x) = 3, so lim f(x) = 0.",
    "Therefore a - 12 <= f(x) < 0, where",
    "a = (7 exp(10/3) - exp(4))/12.",
    "",
    "High-precision endpoint checks (70 decimal digits):",
    f"G(2) = {mp.nstr(G2_exact, 30)}",
    f"G(4) = {mp.nstr(G4_exact, 30)}",
    f"R(0) = {mp.nstr(R0, 30)}",
    f"R(2) = {mp.nstr(R2, 30)}",
    f"f(0) = {mp.nstr(f0, 30)}",
    f"a    = {mp.nstr(a_mp, 30)}",
    f"a-12 = {mp.nstr(a_mp - 12, 30)}",
    "Endpoint identity f(0) = a - 12: PASS",
    "",
    f"Algebraic identity spot-check error = {mp.nstr(identity_error, 8)}",
    "Identity check: PASS",
    "",
    "Finite-grid checks: 6000 equally spaced points on [0, 50]",
    f"min(f(x) - (a-12)) = {np.min(lower_margin):.12e}: PASS",
    f"min(-f(x)) = {np.min(upper_margin):.12e}: PASS",
    f"min consecutive increment = {np.min(increments):.12e}: PASS",
    f"f(0) numerical = {fx[0]:.15e}",
    f"f(50) numerical = {fx[-1]:.15e}",
    "",
    "",
    "Direct logarithmic inequality checks:",
    f"min D(x) = {np.min(D_values):.12e}: PASS",
    f"min (4x+a) = {np.min(lower_numerator):.12e}: PASS",
    f"min (4x+12) = {np.min(upper_numerator):.12e}: PASS",
    f"min lower logarithmic margin = "
    f"{np.min(lower_log_margin):.12e}: PASS",
    f"min upper logarithmic margin = "
    f"{np.min(upper_log_margin):.12e}: PASS",
    "LIMITATION:",
    "Finite-grid checks are numerical evidence only.",
    "The global monotonicity follows analytically from the convexity",
    "of R in Lemma 4.2, and the limit follows from R(x) -> 3.",
    "The graph is illustrative and is not a proof.",
]

result_text = "\n".join(lines) + "\n"

(OUT / "lemma_4_3_verification_results.txt").write_text(
    result_text, encoding="utf-8"
)

print(result_text)


# ------------------------------------------------------------
# Graph of the auxiliary function
# ------------------------------------------------------------

fig, ax = plt.subplots(figsize=(9, 5.5))

ax.plot(x, fx, linewidth=2, label=r"$f(x)=R(x+2)-R(x)$")
ax.axhline(0.0, linestyle="--", linewidth=1.2, label=r"Limit: $0$")
ax.axhline(
    float(a_mp - 12),
    linestyle=":",
    linewidth=1.2,
    label=r"$f(0)=a-12$",
)
ax.scatter([0], [float(f0)], zorder=4)

ax.set_xlabel(r"$x$")
ax.set_ylabel(r"$f(x)$")
ax.set_title("Hegazy et al. (2019), Lemma 4.3")
ax.grid(True, alpha=0.3)
ax.legend()

fig.tight_layout()

graph_path = OUT / "lemma_4_3_auxiliary_function.png"
fig.savefig(graph_path, dpi=220)
plt.close(fig)

print(f"Saved graph: {graph_path}")
