import mpmath as mp


def G(h, x):
    """Generalized Bateman G-function."""
    return mp.digamma((x + h) / 2) - mp.digamma(x / 2)


def kernel(h, t):
    """Kernel for G_h(x) - 2/x - h(2-h)/(2x^2)."""
    return (
        2 * (1 - mp.exp(-h * t)) / (1 - mp.exp(-2 * t))
        - 2
        - h * (2 - h) * t / 2
    )


def verify():
    mp.mp.dps = 80

    h_values = [
        mp.mpf("0.25"),
        mp.mpf("0.5"),
        mp.mpf("1.0"),
        mp.mpf("1.5"),
        mp.mpf("1.75"),
    ]

    x_values = [
        mp.mpf("0.01"),
        mp.mpf("0.1"),
        mp.mpf("0.5"),
        mp.mpf("1"),
        mp.mpf("2"),
        mp.mpf("5"),
        mp.mpf("10"),
        mp.mpf("50"),
        mp.mpf("100"),
    ]

    t_values = [
        mp.mpf("0.001"),
        mp.mpf("0.01"),
        mp.mpf("0.1"),
        mp.mpf("0.5"),
        mp.mpf("1"),
        mp.mpf("2"),
        mp.mpf("5"),
        mp.mpf("10"),
    ]

    print("=" * 72)
    print("LEMMA 4.1 — NUMERICAL VERIFICATION")
    print("=" * 72)
    print("Working precision:", mp.mp.dps, "decimal digits")

    kernel_tests = 0
    inequality_tests = 0
    stronger_tests = 0
    minimum_kernel = mp.inf
    maximum_difference = -mp.inf

    for h in h_values:
        for t in t_values:
            value = kernel(h, t)
            kernel_tests += 1
            minimum_kernel = min(minimum_kernel, value)

            assert value < 0, (
                f"Kernel sign failure: h={h}, t={t}, K={value}"
            )

        for x in x_values:
            gx = G(h, x)

            published_gap = (
                gx - 2 / x - h * (2 - h) / (2 * x**2)
            )
            stronger_gap = gx - 2 / x

            inequality_tests += 1
            stronger_tests += 1
            maximum_difference = max(maximum_difference, published_gap)

            assert published_gap < 0, (
                f"Published bound failure: h={h}, x={x}"
            )
            assert stronger_gap < 0, (
                f"Stronger bound failure: h={h}, x={x}"
            )

    print("Kernel sign tests:", kernel_tests)
    print("Published inequality tests:", inequality_tests)
    print("Stronger inequality tests:", stronger_tests)
    print("All tested kernel values are strictly negative.")
    print("All tested inequality differences are strictly negative.")
    print("Maximum published-bound difference:", mp.nstr(maximum_difference, 35))
    print("Minimum kernel value:", mp.nstr(minimum_kernel, 35))

    print("\nNUMERICAL VERIFICATION: PASS")


if __name__ == "__main__":
    verify()
