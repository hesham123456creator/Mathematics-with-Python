"""High-precision numerical verification of Nantomah (2019), Theorem 2.3."""

import mpmath as mp


mp.mp.dps = 80


def beta(x):
    """Nielsen's beta function."""
    return (mp.digamma((x + 1) / 2) - mp.digamma(x / 2)) / 2


def verify():
    x_values = [
        mp.mpf(10) ** (-8 + 16 * i / 299)
        for i in range(300)
    ]

    parameter_pairs = [
        (mp.mpf("0"), mp.mpf("0.1")),
        (mp.mpf("0"), mp.mpf("0.5")),
        (mp.mpf("0"), mp.mpf("1")),
        (mp.mpf("0"), mp.mpf("2")),
        (mp.mpf("0.1"), mp.mpf("0.5")),
        (mp.mpf("0.1"), mp.mpf("1")),
        (mp.mpf("0.5"), mp.mpf("1")),
        (mp.mpf("0.5"), mp.mpf("2")),
        (mp.mpf("1"), mp.mpf("2")),
        (mp.mpf("1"), mp.mpf("5")),
        (mp.mpf("2"), mp.mpf("5")),
        (mp.mpf("2"), mp.mpf("10")),
        (mp.mpf("5"), mp.mpf("10")),
    ]

    minimum_lower_margin = mp.inf
    minimum_upper_margin = mp.inf
    total_tests = 0

    for r, s in parameter_pairs:
        for x in x_values:
            actual = beta(x + r) - beta(x + s)
            lower = (s - r) / (2 * (x + s) ** 2)
            upper = (s - r) / (x + r) ** 2

            lower_margin = actual - lower
            upper_margin = upper - actual

            if not (lower_margin > 0 and upper_margin > 0):
                print("FAIL")
                print(f"x = {mp.nstr(x, 20)}")
                print(f"r = {mp.nstr(r, 20)}")
                print(f"s = {mp.nstr(s, 20)}")
                print(f"lower margin = {mp.nstr(lower_margin, 30)}")
                print(f"upper margin = {mp.nstr(upper_margin, 30)}")
                return

            minimum_lower_margin = min(
                minimum_lower_margin, lower_margin
            )
            minimum_upper_margin = min(
                minimum_upper_margin, upper_margin
            )
            total_tests += 1

    print("NANTOMAH (2019), THEOREM 2.3")
    print("=" * 48)
    print("Precision:", mp.mp.dps, "decimal digits")
    print("Number of x-values:", len(x_values))
    print("Number of parameter pairs:", len(parameter_pairs))
    print("Total test cases:", total_tests)
    print("x interval: [1e-8, 1e8]")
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
