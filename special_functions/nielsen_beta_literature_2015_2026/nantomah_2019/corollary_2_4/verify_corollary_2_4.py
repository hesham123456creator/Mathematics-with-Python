"""High-precision verification of Nantomah (2019), Corollary 2.4."""

import mpmath as mp

mp.mp.dps = 80


def beta(x):
    """Nielsen's beta function."""
    return (
        mp.digamma((x + 1) / 2) - mp.digamma(x / 2)
    ) / 2


def verify():
    x_values = [
        mp.mpf(10) ** (-8 + 16 * i / 999)
        for i in range(1000)
    ]

    minimum_lower_margin = mp.inf
    minimum_upper_margin = mp.inf

    for x in x_values:
        actual = beta(x)
        lower = 1 / (4 * (x + 1) ** 2) + 1 / (2 * x)
        upper = 1 / (2 * x) + 1 / (2 * x ** 2)

        lower_margin = actual - lower
        upper_margin = upper - actual

        if not (lower_margin > 0 and upper_margin > 0):
            print("FAIL")
            print("x =", mp.nstr(x, 30))
            print("Lower margin =", mp.nstr(lower_margin, 30))
            print("Upper margin =", mp.nstr(upper_margin, 30))
            return

        minimum_lower_margin = min(
            minimum_lower_margin, lower_margin
        )
        minimum_upper_margin = min(
            minimum_upper_margin, upper_margin
        )

    print("NANTOMAH (2019), COROLLARY 2.4")
    print("=" * 48)
    print("Precision:", mp.mp.dps, "decimal digits")
    print("Number of test points:", len(x_values))
    print("Test interval: [1e-8, 1e8]")
    print("Result: PASS")
    print(
        "Minimum lower margin:",
        mp.nstr(minimum_lower_margin, 15)
    )
    print(
        "Minimum upper margin:",
        mp.nstr(minimum_upper_margin, 15)
    )


if __name__ == "__main__":
    verify()
