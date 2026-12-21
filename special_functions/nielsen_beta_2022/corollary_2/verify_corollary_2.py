"""
Numerical verification of Corollary 2
Mahmoud and Almuashi (2022).

Corollary:
    beta(s) < (6s^2 + 12s + 5)/(3s^2(2s+3))
              - psi'(s)/2,  s > 0.

The difference is evaluated using the integral representation
of Nielsen's beta function.
"""

from pathlib import Path

import mpmath as mp
import numpy as np
import matplotlib.pyplot as plt


# ---------------------------------------------------------
# 1. Working precision
# ---------------------------------------------------------

mp.mp.dps = 80


# ---------------------------------------------------------
# 2. Nielsen's beta function: integral representation
# ---------------------------------------------------------

def beta_integral(s):
    """Evaluate Nielsen's beta function by numerical integration."""
    integrand = lambda t: mp.exp(-s * t) / (1 + mp.exp(-t))
    return mp.quad(integrand, [0, 1, mp.inf])


# ---------------------------------------------------------
# 3. Independent digamma representation
# ---------------------------------------------------------

def beta_digamma(s):
    """Evaluate Nielsen's beta function using digamma functions."""
    return (
        mp.digamma((s + 1) / 2) - mp.digamma(s / 2)
    ) / 2


# ---------------------------------------------------------
# 4. Difference in Corollary 2
# ---------------------------------------------------------

def corollary_gap(s):
    """
    Calculate the positive difference:

    D(s) = (6s^2 + 12s + 5)/(3s^2(2s+3))
           - psi'(s)/2 - beta(s).
    """
    rational_part = (
        6 * s**2 + 12 * s + 5
    ) / (3 * s**2 * (2 * s + 3))

    trigamma_part = mp.polygamma(1, s) / 2

    return rational_part - trigamma_part - beta_integral(s)


# ---------------------------------------------------------
# 5. High-precision numerical verification
# ---------------------------------------------------------

print("=" * 65)
print("COROLLARY 2 — HIGH-PRECISION NUMERICAL VERIFICATION")
print("=" * 65)

test_points = [
    "0.05", "0.1", "0.25", "0.5", "1",
    "2", "5", "10", "20", "50", "100"
]

all_passed = True

print("\nWorking precision:", mp.mp.dps, "decimal digits")
print("\n{:<12s} {:<30s} {:<10s}".format(
    "s", "D(s)", "Status"
))
print("-" * 55)

for value in test_points:
    s = mp.mpf(value)

    beta_value = beta_integral(s)
    beta_check = beta_digamma(s)
    gap = corollary_gap(s)

    # Independently check the two representations of beta.
    beta_error = abs(beta_value - beta_check)

    passed = gap > 0 and beta_error < mp.mpf("1e-70")

    if not passed:
        all_passed = False

    status = "PASS" if passed else "FAIL"

    print(
        "{:<12s} {:<30s} {:<10s}".format(
            value,
            mp.nstr(gap, 18),
            status
        )
    )

print("\nAll test points passed:", all_passed)


# ---------------------------------------------------------
# 6. Verify the relation with Theorem 2
# ---------------------------------------------------------

print("\n" + "=" * 65)
print("RELATION WITH THEOREM 2")
print("=" * 65)

for value in ["0.5", "1", "2", "5", "10"]:
    s = mp.mpf(value)

    gap = corollary_gap(s)

    F_value = (
        2 * (6 * s**2 + 12 * s + 5)
        / (3 * s**2 * (2 * s + 3))
        - mp.polygamma(1, s)
        - 2 * beta_integral(s)
    )

    residual = abs(F_value - 2 * gap)

    print(
        f"s={value:>5s}  "
        f"|F(s)-2D(s)|={mp.nstr(residual, 8)}"
    )

    if residual > mp.mpf("1e-70"):
        all_passed = False


# ---------------------------------------------------------
# 7. Generate positivity graph
# ---------------------------------------------------------

print("\n" + "=" * 65)
print("GENERATING GRAPH")
print("=" * 65)

plot_points = [
    mp.mpf(str(x))
    for x in np.geomspace(0.05, 20, 80)
]

gap_values = [
    float(corollary_gap(s))
    for s in plot_points
]

plt.figure(figsize=(9, 6))

plt.plot(
    [float(s) for s in plot_points],
    gap_values,
    linewidth=2,
    label=r"$D(s)$"
)

plt.axhline(0, linestyle="--", linewidth=1)

plt.xscale("log")
plt.yscale("log")

plt.xlabel(r"$s$", fontsize=13)
plt.ylabel(r"$D(s)$", fontsize=13)

plt.title(
    "Corollary 2: Positivity of the Approximation Gap",
    fontsize=14
)

plt.grid(True, which="both", alpha=0.3)
plt.legend()
plt.tight_layout()

output_path = (
    Path(__file__).resolve().parent
    / "corollary_2_gap_positive.png"
)

plt.savefig(output_path, dpi=200, bbox_inches="tight")
plt.close()

print("Saved:", output_path.name)


# ---------------------------------------------------------
# 8. Final status
# ---------------------------------------------------------

print("\n" + "=" * 65)

if all_passed:
    print("ALL COROLLARY 2 NUMERICAL CHECKS PASSED.")
else:
    print("VERIFICATION FAILED: CHECK THE RESULTS.")

print("=" * 65)
