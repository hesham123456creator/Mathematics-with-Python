"""
Numerical verification of Nantomah (2019), Theorem 2.10.

Verifies inequalities (15) and (16), together with the
strict sharpness of the second pair.

Precision: 80 decimal digits.
Test interval: [1e-8, 1e8].
"""

import mpmath as mp


mp.mp.dps = 80

N = 1000
X_MIN = mp.mpf("1e-8")
X_MAX = mp.mpf("1e8")


def beta_function(x):
    """Nielsen beta function."""
    return (
        mp.digamma((x + 1) / 2)
        - mp.digamma(x / 2)
    ) / 2


def trigamma(x):
    """Trigamma function."""
    return mp.polygamma(1, x)


def calculate_bounds(x):
    """Calculate the four bounds in Theorem 2.10."""

    beta = beta_function(x)

    lower_15 = mp.mpf(1) / 4 * trigamma((x + 1) / 2)
    upper_15 = mp.mpf(1) / 4 * trigamma(x / 2)

    lower_16 = mp.mpf(1) / 4 * trigamma(x / 2 + mp.mpf(1) / 4)

    upper_16 = mp.mpf(1) / 8 * (
        trigamma(x / 2)
        + trigamma(x / 2 + mp.mpf(1) / 2)
    )

    return beta, lower_15, upper_15, lower_16, upper_16


def main():
    min_lower_15 = mp.inf
    min_upper_15 = mp.inf
    min_lower_16 = mp.inf
    min_upper_16 = mp.inf

    min_lower_improvement = mp.inf
    min_upper_improvement = mp.inf

    failures = []

    for i in range(N):
        exponent = (
            mp.mpf(-8)
            + mp.mpf(16) * i / (N - 1)
        )
        x = mp.power(10, exponent)

        (
            beta,
            lower_15,
            upper_15,
            lower_16,
            upper_16,
        ) = calculate_bounds(x)

        # Margins for inequalities (15).
        margin_lower_15 = beta - lower_15
        margin_upper_15 = upper_15 - beta

        # Margins for inequalities (16).
        margin_lower_16 = beta - lower_16
        margin_upper_16 = upper_16 - beta

        # Strict improvement of the second pair.
        lower_improvement = lower_16 - lower_15
        upper_improvement = upper_15 - upper_16

        min_lower_15 = min(min_lower_15, margin_lower_15)
        min_upper_15 = min(min_upper_15, margin_upper_15)

        min_lower_16 = min(min_lower_16, margin_lower_16)
        min_upper_16 = min(min_upper_16, margin_upper_16)

        min_lower_improvement = min(
            min_lower_improvement,
            lower_improvement,
        )
        min_upper_improvement = min(
            min_upper_improvement,
            upper_improvement,
        )

        if not (
            lower_15 < beta < upper_15
            and lower_16 < beta < upper_16
            and lower_16 > lower_15
            and upper_16 < upper_15
        ):
            failures.append(x)

    print("=" * 65)
    print("NANTOMAH (2019), THEOREM 2.10")
    print("=" * 65)
    print(f"Precision: {mp.mp.dps} decimal digits")
    print(f"Number of test points: {N}")
    print(f"Test interval: [{mp.nstr(X_MIN, 8)}, "
          f"{mp.nstr(X_MAX, 8)}]")
    print()

    print("INEQUALITY (15)")
    print("-" * 65)
    print(
        "Minimum lower margin:",
        mp.nstr(min_lower_15, 15),
    )
    print(
        "Minimum upper margin:",
        mp.nstr(min_upper_15, 15),
    )
    print()

    print("INEQUALITY (16)")
    print("-" * 65)
    print(
        "Minimum lower margin:",
        mp.nstr(min_lower_16, 15),
    )
    print(
        "Minimum upper margin:",
        mp.nstr(min_upper_16, 15),
    )
    print()

    print("SHARPNESS COMPARISON")
    print("-" * 65)
    print(
        "Minimum lower-bound improvement:",
        mp.nstr(min_lower_improvement, 15),
    )
    print(
        "Minimum upper-bound improvement:",
        mp.nstr(min_upper_improvement, 15),
    )
    print()

    if not failures:
        print("RESULT: PASS")
        print("All inequalities and sharpness comparisons hold.")
    else:
        print("RESULT: FAIL")
        print(f"Number of failures: {len(failures)}")
        print("First failing x:", mp.nstr(failures[0], 20))

    print("=" * 65)


if __name__ == "__main__":
    main()
