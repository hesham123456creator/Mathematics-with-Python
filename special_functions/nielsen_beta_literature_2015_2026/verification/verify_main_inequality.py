"""
Numerical verification of Theorem 1 (2016).

Converted inequality for Nielsen's beta function:

1/(4*x**2 + 3) < beta(x) - 1/(2*x) < 1/(4*x**2)

Domain: x > 0
Precision: 60 decimal digits
"""

import sys
from pathlib import Path

import mpmath as mp

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from formulas.nielsen_beta import nielsen_beta


def verify_main_inequality():
    mp.mp.dps = 60

    number_of_points = 1000

    min_lower_margin = mp.inf
    min_upper_margin = mp.inf

    x_lower = None
    x_upper = None

    print("VERIFICATION OF THE MAIN NIELSEN BETA INEQUALITY")
    print("=" * 75)
    print("Theorem 1, Mahmoud and Agarwal (2016)")
    print("Testing interval: [1e-4, 1e4]")
    print(f"Number of points: {number_of_points}")
    print("Precision: 60 decimal digits")
    print("=" * 75)

    for i in range(number_of_points):

        exponent = mp.mpf(-4) + (
            mp.mpf(8) * i / (number_of_points - 1)
        )

        x = mp.power(10, exponent)

        beta = nielsen_beta(x, dps=60)

        remainder = beta - 1 / (2 * x)

        lower_bound = 1 / (4 * x**2 + 3)
        upper_bound = 1 / (4 * x**2)

        lower_margin = remainder - lower_bound
        upper_margin = upper_bound - remainder

        if lower_margin <= 0 or upper_margin <= 0:
            print("\nCOUNTEREXAMPLE DETECTED!")
            print("x =", mp.nstr(x, 30))
            print("Lower margin =", mp.nstr(lower_margin, 30))
            print("Upper margin =", mp.nstr(upper_margin, 30))
            return False

        if lower_margin < min_lower_margin:
            min_lower_margin = lower_margin
            x_lower = x

        if upper_margin < min_upper_margin:
            min_upper_margin = upper_margin
            x_upper = x

    print("\nRESULT: PASS")
    print("All 1000 test points satisfy both inequalities.")

    print("\nMinimum lower margin:")
    print(mp.nstr(min_lower_margin, 40))
    print("At x =", mp.nstr(x_lower, 20))

    print("\nMinimum upper margin:")
    print(mp.nstr(min_upper_margin, 40))
    print("At x =", mp.nstr(x_upper, 20))

    return True


if __name__ == "__main__":
    verify_main_inequality()
