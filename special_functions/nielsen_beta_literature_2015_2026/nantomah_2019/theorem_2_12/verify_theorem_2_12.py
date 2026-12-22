"""
High-precision numerical verification of Nantomah (2019), Theorem 2.12.

Tests the strict inequalities:

 exp(beta(x + 1/2)) < Gamma(x/2) Gamma(x/2 + 1)
                              / Gamma(x/2 + 1/2)^2
                         < exp(1/(2x))

for x > 0.
"""

import mpmath as mp


mp.mp.dps = 80


def beta_function(x):
    """Nielsen beta function."""
    return mp.mpf("0.5") * (
        mp.digamma((x + 1) / 2)
        - mp.digamma(x / 2)
    )


def gamma_ratio(x):
    """Gamma-function ratio appearing in Theorem 2.12."""
    return (
        mp.gamma(x / 2)
        * mp.gamma(x / 2 + 1)
        / mp.gamma(x / 2 + mp.mpf("0.5")) ** 2
    )


def verify_theorem():
    """Verify both strict inequalities over a logarithmic grid."""

    number_of_points = 1000
    x_min = mp.mpf("1e-8")
    x_max = mp.mpf("1e8")

    min_lower_margin = mp.inf
    min_upper_margin = mp.inf

    worst_lower_x = None
    worst_upper_x = None

    for i in range(number_of_points):
        exponent = (
            mp.log10(x_min)
            + i * (mp.log10(x_max) - mp.log10(x_min))
            / (number_of_points - 1)
        )
        x = mp.power(10, exponent)

        beta_value = beta_function(x + mp.mpf("0.5"))
        ratio = gamma_ratio(x)

        lower_bound = mp.exp(beta_value)
        upper_bound = mp.exp(1 / (2 * x))

        lower_margin = ratio - lower_bound
        upper_margin = upper_bound - ratio

        if lower_margin <= 0:
            print("FAIL: Lower inequality at x =", mp.nstr(x, 20))
            return False

        if upper_margin <= 0:
            print("FAIL: Upper inequality at x =", mp.nstr(x, 20))
            return False

        if lower_margin < min_lower_margin:
            min_lower_margin = lower_margin
            worst_lower_x = x

        if upper_margin < min_upper_margin:
            min_upper_margin = upper_margin
            worst_upper_x = x

    print("=" * 65)
    print("NANTOMAH (2019), THEOREM 2.12")
    print("=" * 65)
    print("Precision:", mp.mp.dps, "decimal digits")
    print("Number of test points:", number_of_points)
    print("Test interval: [1e-8, 1e8]")
    print()
    print("STRICT LOWER INEQUALITY")
    print("-" * 65)
    print("Minimum lower margin:",
          mp.nstr(min_lower_margin, 15))
    print("At x =", mp.nstr(worst_lower_x, 15))
    print()
    print("STRICT UPPER INEQUALITY")
    print("-" * 65)
    print("Minimum upper margin:",
          mp.nstr(min_upper_margin, 15))
    print("At x =", mp.nstr(worst_upper_x, 15))
    print()
    print("RESULT: PASS")
    print("Both strict inequalities hold at all tested points.")
    print("=" * 65)

    return True


if __name__ == "__main__":
    verify_theorem()
