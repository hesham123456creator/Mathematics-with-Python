"""
Numerical verification of Mahmoud and Agarwal (2016),
equations (27), (29), (30), and (31).

The checks use the existing Nielsen beta implementation.
They provide numerical evidence, not an independent proof.
"""

import sys
from pathlib import Path

import mpmath as mp

PROJECT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT / "formulas"))

from nielsen_beta import nielsen_beta


def check_general_inequality():
    """Check the beta-form of equations (27) and (29)."""
    count = 0

    for j in range(61):
        a = mp.power(10, mp.mpf(-3) + mp.mpf(j) / 10)
        beta = nielsen_beta(a, dps=80)

        lower = 1 / (2 * a) + 1 / (4 * a**2 + 3)
        upper = 1 / (2 * a) + 1 / (4 * a**2)

        assert lower < beta < upper, f"General inequality failed at a={a}"
        count += 1

    return count


def check_harmonic_remainder():
    """Check the special harmonic-remainder bounds in equation (30)."""
    count = 0

    for n in range(201):
        a = mp.mpf(n + 1)
        beta = nielsen_beta(a, dps=80)

        lower = mp.mpf(4 * n**2 + 10 * n + 9) / (
            2 * (n + 1) * (4 * n**2 + 8 * n + 7)
        )

        upper = mp.mpf(2 * n + 3) / (4 * (n + 1)**2)

        assert lower < beta < upper, f"Equation (30) failed at n={n}"
        count += 1

    return count


def check_odd_denominator_remainder():
    """Check the odd-denominator remainder bounds in equation (31)."""
    count = 0

    for n in range(201):
        x = mp.mpf(n) + mp.mpf("0.5")
        remainder = nielsen_beta(x, dps=80) / 2

        lower = mp.mpf(4 * n**2 + 6 * n + 5) / (
            8 * (2 * n + 1) * (n**2 + n + 1)
        )

        upper = mp.mpf(n + 1) / (2 * n + 1)**2

        assert lower < remainder < upper, (
            f"Equation (31) failed at n={n}"
        )
        count += 1

    return count


def main():
    with mp.workdps(80):
        general = check_general_inequality()
        harmonic = check_harmonic_remainder()
        odd = check_odd_denominator_remainder()

        print("=" * 65)
        print("ALTERNATING-SERIES BOUNDS: NUMERICAL VERIFICATION")
        print("=" * 65)
        print(f"General inequality (27)/(29): {general} checks PASSED")
        print(f"Harmonic remainder (30):      {harmonic} checks PASSED")
        print(f"Odd-denominator remainder (31): {odd} checks PASSED")
        print("-" * 65)
        print(f"TOTAL: {general + harmonic + odd} checks PASSED")
        print("All tested strict inequalities hold.")
        print("These are numerical checks, not analytical proofs.")
        print("=" * 65)


if __name__ == "__main__":
    main()
