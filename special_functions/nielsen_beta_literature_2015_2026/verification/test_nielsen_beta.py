"""
Verification of Nielsen's Beta Function
"""

import sys
from pathlib import Path

import mpmath as mp

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from formulas.nielsen_beta import nielsen_beta


def verify_identity():
    mp.mp.dps = 50

    test_points = [
        mp.mpf("0.5"),
        mp.mpf("1"),
        mp.mpf("2"),
        mp.mpf("5"),
        mp.mpf("10"),
        mp.mpf("20"),
    ]

    print("VERIFICATION: G(x) = 2 beta(x)")
    print("=" * 65)

    for x in test_points:
        beta_value = nielsen_beta(x, dps=50)

        g_value = (
            mp.digamma((x + 1) / 2)
            - mp.digamma(x / 2)
        )

        error = abs(g_value - 2 * beta_value)

        print(f"x = {mp.nstr(x, 5)}")
        print(f"beta(x) = {mp.nstr(beta_value, 30)}")
        print(f"G(x)    = {mp.nstr(g_value, 30)}")
        print(f"Error   = {mp.nstr(error, 5)}")
        print("-" * 65)

        assert error < mp.mpf("1e-45")

    print("PASS: All identity tests completed.")


if __name__ == "__main__":
    verify_identity()
