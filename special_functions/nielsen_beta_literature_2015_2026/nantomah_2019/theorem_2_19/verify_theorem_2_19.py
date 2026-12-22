import mpmath as mp


def beta(x):
    """Nielsen beta function."""
    return (
        mp.digamma((x + 1) / 2) - mp.digamma(x / 2)
    ) / 2


def verify():
    mp.mp.dps = 80

    points = [
        mp.mpf("1e-8") * (mp.mpf("1e16") ** (mp.mpf(k) / 999))
        for k in range(1000)
    ]

    min_lower = mp.inf
    min_upper = mp.inf
    x_lower = None
    x_upper = None

    for x in points:
        F = (
            mp.loggamma(1 + x / 2)
            - mp.loggamma(mp.mpf("0.5") + x / 2)
        )
        integral_value = F + mp.log(mp.pi) / 2

        lower_margin = (
            integral_value - (x / 2) * beta(1 + x / 2)
        )
        upper_margin = (
            (x / 2) * (mp.log(2) + beta(x + 1))
            - integral_value
        )

        if lower_margin <= 0 or upper_margin <= 0:
            print("FAIL")
            print("x =", mp.nstr(x, 30))
            print("Lower margin =", mp.nstr(lower_margin, 30))
            print("Upper margin =", mp.nstr(upper_margin, 30))
            return

        if lower_margin < min_lower:
            min_lower = lower_margin
            x_lower = x

        if upper_margin < min_upper:
            min_upper = upper_margin
            x_upper = x

    print("THEOREM 2.19 — NUMERICAL VERIFICATION")
    print("Precision:", mp.mp.dps, "decimal digits")
    print("Number of test points:", len(points))
    print("Test interval: [1e-8, 1e8]")
    print("Lower inequality: PASS")
    print("Upper inequality: PASS")
    print("Minimum lower margin:", mp.nstr(min_lower, 30))
    print("Location:", mp.nstr(x_lower, 20))
    print("Minimum upper margin:", mp.nstr(min_upper, 30))
    print("Location:", mp.nstr(x_upper, 20))
    print("OVERALL RESULT: PASS")


if __name__ == "__main__":
    verify()
