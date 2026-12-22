import mpmath as mp


def beta_nielsen(t):
    """Nielsen's beta function."""
    return mp.mpf("0.5") * (
        mp.digamma((t + 1) / 2) - mp.digamma(t / 2)
    )


def verify_theorem():
    mp.mp.dps = 80

    number_of_points = 1000
    x_min = mp.mpf("1e-8")
    x_max = mp.mpf("1e8")

    log_min = mp.log10(x_min)
    log_max = mp.log10(x_max)

    minimum_lower_margin = mp.inf
    minimum_upper_margin = mp.inf
    x_at_lower_minimum = None
    x_at_upper_minimum = None

    failures = []

    for i in range(number_of_points):
        exponent = log_min + (
            log_max - log_min
        ) * i / (number_of_points - 1)

        x = mp.power(10, exponent)

        log_gamma_ratio = (
            mp.loggamma(x / 2 + 1)
            - mp.loggamma(x / 2 + mp.mpf("0.5"))
        )

        beta_value = beta_nielsen(x + 1)

        lower_margin = (
            log_gamma_ratio
            + mp.log(mp.pi) / 2
            - x * beta_value
        )

        upper_margin = (
            x * mp.log(2)
            - mp.log(mp.pi) / 2
            - log_gamma_ratio
        )

        if lower_margin < minimum_lower_margin:
            minimum_lower_margin = lower_margin
            x_at_lower_minimum = x

        if upper_margin < minimum_upper_margin:
            minimum_upper_margin = upper_margin
            x_at_upper_minimum = x

        if lower_margin <= 0 or upper_margin <= 0:
            failures.append((x, lower_margin, upper_margin))

    print("=" * 72)
    print("THEOREM 2.18 — NUMERICAL VERIFICATION")
    print("Nantomah (2019)")
    print("=" * 72)
    print(f"Working precision: {mp.mp.dps} decimal digits")
    print(f"Number of test points: {number_of_points}")
    print(f"Testing interval: [{mp.nstr(x_min, 8)}, {mp.nstr(x_max, 8)}]")
    print()

    print("LOWER INEQUALITY")
    print("Minimum logarithmic margin:")
    print(mp.nstr(minimum_lower_margin, 30))
    print("Location:")
    print(mp.nstr(x_at_lower_minimum, 20))
    print()

    print("UPPER INEQUALITY")
    print("Minimum logarithmic margin:")
    print(mp.nstr(minimum_upper_margin, 30))
    print("Location:")
    print(mp.nstr(x_at_upper_minimum, 20))
    print()

    if failures:
        print("RESULT: FAIL")
        print(f"Number of failing points: {len(failures)}")
        for x, lower, upper in failures[:10]:
            print(
                "x =", mp.nstr(x, 15),
                "lower margin =", mp.nstr(lower, 15),
                "upper margin =", mp.nstr(upper, 15),
            )
    else:
        print("RESULT: PASS")
        print(
            "Both strict inequalities hold at all tested points."
        )

    print("=" * 72)


if __name__ == "__main__":
    verify_theorem()
