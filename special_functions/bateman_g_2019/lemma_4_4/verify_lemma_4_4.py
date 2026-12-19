
from pathlib import Path

import numpy as np
import mpmath as mp
import matplotlib.pyplot as plt
from scipy.special import digamma, polygamma


# ============================================================
# Hegazy et al. (2019), Lemma 4.4
#
# Numerical verification of:
#
# [(x + alpha) exp(-2G(x+2)) - (x+1)] / Q(x)
#       < G'(x+2) <
# [(x + 2) exp(-2G(x+2)) - (x+1)] / Q(x)
#
# Q(x) = x^2 + 2x + 4/3
# alpha = (2*pi^2 - 15)*exp(4)/144
# ============================================================

OUTPUT_DIR = Path(__file__).resolve().parent
RESULTS_FILE = OUTPUT_DIR / "lemma_4_4_verification_results.txt"
BOUNDS_PLOT = OUTPUT_DIR / "lemma_4_4_bounds.png"
MARGINS_PLOT = OUTPUT_DIR / "lemma_4_4_margins.png"

mp.mp.dps = 80

alpha_mp = (2 * mp.pi**2 - 15) * mp.exp(4) / 144
beta_mp = mp.mpf(2)


# ------------------------------------------------------------
# Double-precision functions for plotting
# ------------------------------------------------------------

alpha = float(alpha_mp)


def G(x):
    return digamma((x + 3) / 2) - digamma((x + 2) / 2)


def G_prime(x):
    return 0.5 * (
        polygamma(1, (x + 3) / 2)
        - polygamma(1, (x + 2) / 2)
    )


def Q(x):
    return x**2 + 2*x + 4/3


def lower_bound(x):
    return (
        (x + alpha) * np.exp(-2 * G(x)) - (x + 1)
    ) / Q(x)


def upper_bound(x):
    return (
        (x + 2) * np.exp(-2 * G(x)) - (x + 1)
    ) / Q(x)


# ------------------------------------------------------------
# High-precision functions
# ------------------------------------------------------------

def gm(t):
    return (
        mp.digamma((t + 3) / 2)
        - mp.digamma((t + 2) / 2)
    )


def gpm(t):
    return (
        mp.polygamma(1, (t + 3) / 2)
        - mp.polygamma(1, (t + 2) / 2)
    ) / 2


def qm(t):
    return t**2 + 2*t + mp.mpf(4)/3


def rm(t):
    return (mp.exp(2 * gm(t)) - 1) * qm(t) - 2*t


def rprime_formula(t):
    return (
        2 * mp.exp(2 * gm(t)) * gpm(t) * qm(t)
        + 2 * (t + 1) * (mp.exp(2 * gm(t)) - 1)
        - 2
    )


# ------------------------------------------------------------
# 1. Exact endpoint values and lower-constant sharpness
# ------------------------------------------------------------

G2_exact = 2 - 2 * mp.log(2)
Gp2_exact = mp.pi**2 / 6 - 2

Q0 = mp.mpf(4) / 3

lower_at_zero = (
    alpha_mp * mp.exp(-2 * G2_exact) - 1
) / Q0

endpoint_error = abs(lower_at_zero - Gp2_exact)

R0_exact = (mp.exp(4) - 16) / 12

Rprime0_exact = (
    (2 * mp.pi**2 - 15) * mp.exp(4) / 72 - 4
)

# Verify the endpoint identities numerically.
assert abs(gm(mp.mpf(0)) - G2_exact) < mp.mpf("1e-70")
assert abs(gpm(mp.mpf(0)) - Gp2_exact) < mp.mpf("1e-70")
assert endpoint_error < mp.mpf("1e-70")
assert abs(rm(mp.mpf(0)) - R0_exact) < mp.mpf("1e-70")
assert abs(rprime_formula(mp.mpf(0)) - Rprime0_exact) < mp.mpf("1e-70")


# ------------------------------------------------------------
# 2. Verify the analytic derivative identity for R
# ------------------------------------------------------------

identity_errors = []

for t in [
    mp.mpf("0"),
    mp.mpf("0.1"),
    mp.mpf("0.5"),
    mp.mpf("1"),
    mp.mpf("2"),
    mp.mpf("5"),
    mp.mpf("10"),
    mp.mpf("50"),
]:
    left = rprime_formula(t) / 2 + 2

    right = (
        mp.exp(2 * gm(t))
        * (qm(t) * gpm(t) + t + 1)
        - t
    )

    identity_errors.append(abs(left - right))

max_identity_error = max(identity_errors)

assert max_identity_error < mp.mpf("1e-70")


# ------------------------------------------------------------
# 3. Numerical verification on a positive test grid
# ------------------------------------------------------------

x_grid = np.concatenate([
    np.geomspace(1e-6, 1e-2, 150),
    np.linspace(0.01, 10, 500),
    np.geomspace(10, 100, 150),
])

gp_values = G_prime(x_grid)
lower_values = lower_bound(x_grid)
upper_values = upper_bound(x_grid)

lower_margin = gp_values - lower_values
upper_margin = upper_values - gp_values

lower_pass = np.all(lower_margin > 0)
upper_pass = np.all(upper_margin > 0)

assert lower_pass, "Lower inequality failed on the test grid."
assert upper_pass, "Upper inequality failed on the test grid."


# ------------------------------------------------------------
# 4. High-precision checks at selected points
# ------------------------------------------------------------

high_precision_points = [
    mp.mpf("0.000001"),
    mp.mpf("0.001"),
    mp.mpf("0.1"),
    mp.mpf("1"),
    mp.mpf("5"),
    mp.mpf("10"),
    mp.mpf("100"),
    mp.mpf("1000"),
]

high_precision_pass = True
high_precision_margins = []

for t in high_precision_points:
    actual = gpm(t)

    lower = (
        (t + alpha_mp) * mp.exp(-2 * gm(t)) - (t + 1)
    ) / qm(t)

    upper = (
        (t + 2) * mp.exp(-2 * gm(t)) - (t + 1)
    ) / qm(t)

    lower_gap = actual - lower
    upper_gap = upper - actual

    high_precision_margins.append(
        (t, lower_gap, upper_gap)
    )

    if not (lower_gap > 0 and upper_gap > 0):
        high_precision_pass = False

assert high_precision_pass


# ------------------------------------------------------------
# 5. Numerical asymptotic check for upper sharpness
# ------------------------------------------------------------

# The asymptotic expansion gives:
#
# U_beta(x) - G'(x+2)
# = (beta - 2)/x^2 + (8 - 4*beta)/x^3
#   + O(x^-4).
#
# Thus beta < 2 cannot give the upper inequality
# for all sufficiently large x.

asymptotic_points = [
    mp.mpf("100"),
    mp.mpf("1000"),
    mp.mpf("10000"),
]

asymptotic_data = []

for t in asymptotic_points:
    actual = gpm(t)

    upper = (
        (t + 2) * mp.exp(-2 * gm(t)) - (t + 1)
    ) / qm(t)

    scaled_gap = t**3 * (upper - actual)

    asymptotic_data.append((t, scaled_gap))


# ------------------------------------------------------------
# 6. Plots
# ------------------------------------------------------------

# Avoid displaying the endpoint x=0, where the lower
# inequality becomes equality in the limiting sense.
x_plot = np.geomspace(1e-4, 100, 900)

actual_plot = G_prime(x_plot)
lower_plot = lower_bound(x_plot)
upper_plot = upper_bound(x_plot)

plt.figure(figsize=(9, 6))
plt.plot(x_plot, actual_plot, label="G'(x+2)", linewidth=2)
plt.plot(x_plot, lower_plot, "--", label="Lower bound")
plt.plot(x_plot, upper_plot, "--", label="Upper bound")
plt.xscale("log")
plt.xlabel("x")
plt.ylabel("Value")
plt.title("Hegazy et al. (2019), Lemma 4.4")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig(BOUNDS_PLOT, dpi=300)
plt.close()


plt.figure(figsize=(9, 6))
plt.plot(
    x_grid,
    lower_margin,
    label="G'(x+2) - lower bound"
)
plt.plot(
    x_grid,
    upper_margin,
    label="Upper bound - G'(x+2)"
)
plt.xscale("log")
plt.yscale("log")
plt.xlabel("x")
plt.ylabel("Positive difference")
plt.title("Margins in the two inequalities")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig(MARGINS_PLOT, dpi=300)
plt.close()


# ------------------------------------------------------------
# 7. Save verification report
# ------------------------------------------------------------

lines = [
    "HEGAZY ET AL. (2019), LEMMA 4.4",
    "NUMERICAL VERIFICATION REPORT",
    "=" * 65,
    "",
    "Theorem:",
    "  lower bound < G'(x+2) < upper bound, for x > 0.",
    "",
    f"alpha = {mp.nstr(alpha_mp, 50)}",
    "beta  = 2",
    "",
    "Endpoint values:",
    f"  G(2)       = {mp.nstr(G2_exact, 50)}",
    f"  G'(2)      = {mp.nstr(Gp2_exact, 50)}",
    f"  R(0)       = {mp.nstr(R0_exact, 50)}",
    f"  R'(0)      = {mp.nstr(Rprime0_exact, 50)}",
    "",
    "Lower endpoint sharpness:",
    f"  limiting lower bound = {mp.nstr(lower_at_zero, 50)}",
    f"  G'(2)                = {mp.nstr(Gp2_exact, 50)}",
    f"  absolute difference  = {mp.nstr(endpoint_error, 10)}",
    f"  PASS: {endpoint_error < mp.mpf('1e-70')}",
    "",
    "Analytic derivative identity:",
    f"  maximum identity error = {mp.nstr(max_identity_error, 10)}",
    "  PASS",
    "",
    "Numerical test grid:",
    f"  Number of points = {len(x_grid)}",
    f"  Interval         = [{x_grid.min():.6g}, {x_grid.max():.6g}]",
    f"  Minimum lower margin = {lower_margin.min():.12e}",
    f"  Minimum upper margin = {upper_margin.min():.12e}",
    f"  Lower inequality PASS: {lower_pass}",
    f"  Upper inequality PASS: {upper_pass}",
    "",
    "High-precision verification:",
    f"  Precision = {mp.mp.dps} decimal digits",
    f"  PASS: {high_precision_pass}",
    "",
    "Upper-bound asymptotic check:",
    "  U_beta(x) - G'(x+2)",
    "    = (beta-2)/x^2 + (8-4*beta)/x^3 + O(x^-4).",
    "  Therefore beta=2 is the smallest possible upper constant.",
]

for t, lower_gap, upper_gap in high_precision_margins:
    lines.append(
        f"  x={mp.nstr(t, 8)}: "
        f"lower gap={mp.nstr(lower_gap, 12)}, "
        f"upper gap={mp.nstr(upper_gap, 12)}"
    )

for t, scaled_gap in asymptotic_data:
    lines.append(
        f"  x={mp.nstr(t, 8)}: "
        f"x^3 * upper gap = {mp.nstr(scaled_gap, 15)}"
    )

lines.extend([
    "",
    "IMPORTANT:",
    "This script provides numerical verification and checks",
    "the endpoint and derivative identities. It does not replace",
    "the analytical convexity proof in the original paper.",
    "",
    "Generated plots:",
    f"  {BOUNDS_PLOT.name}",
    f"  {MARGINS_PLOT.name}",
])

RESULTS_FILE.write_text("\n".join(lines) + "\n", encoding="utf-8")

print("\n".join(lines))
print("\nVerification files saved successfully.")
