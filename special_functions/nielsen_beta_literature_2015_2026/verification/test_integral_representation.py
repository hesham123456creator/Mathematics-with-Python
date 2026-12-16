"""
Independent verification of Nielsen's Beta function
using its integral representation.
"""

import sys
from pathlib import Path

import mpmath as mp

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from formulas.nielsen_beta import nielsen_beta


def integral_beta(x):
    # Substitution: t = u**(1/x)
    # This removes the integrable singularity at t = 0.
    return mp.quad(
        lambda u: 1 / (x * (1 + u**(1 / x))),
        [0, 1]
    )


def verify_integral():
    mp.mp.dps = 50

    test_points = [
        mp.mpf("0.5"),
        mp.mpf("1"),
        mp.mpf("2"),
        mp.mpf("5"),
        mp.mpf("10"),
        mp.mpf("20"),
    ]

    print("INDEPENDENT INTEGRAL VERIFICATION")
    print("=" * 70)

    for x in test_points:
        beta_digamma = nielsen_beta(x, dps=50)
        beta_integral = integral_beta(x)

        error = abs(beta_digamma - beta_integral)

        print(f"x = {mp.nstr(x, 5)}")
        print(f"Digamma formula = {mp.nstr(beta_digamma, 35)}")
        print(f"Integral formula = {mp.nstr(beta_integral, 35)}")
        print(f"Absolute error = {mp.nstr(error, 8)}")
        print("-" * 70)

        assert error < mp.mpf("1e-45")

    print("PASS: Integral representation verified.")


if __name__ == "__main__":
    verify_integral()
