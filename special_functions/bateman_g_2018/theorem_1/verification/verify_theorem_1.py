import mpmath as mp


def G(h, x):
    return mp.digamma((x + h) / 2) - mp.digamma(x / 2)


def rho(h, t):
    return (
        2 * (mp.exp(2*t) - mp.exp((2-h)*t))
        - h * (mp.exp(2*t) - 1)
        - h * (2-h) * (mp.exp(2*t) - 1) * t / 2
    )


def verify():
    mp.mp.dps = 80

    h_values = [
        mp.mpf("1.0"),
        mp.mpf("1.1"),
        mp.mpf("1.25"),
        mp.mpf("1.5"),
        mp.mpf("1.75"),
        mp.mpf("1.9"),
        mp.mpf("1.99"),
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

    kernel_tests = 0
    inequality_tests = 0
    maximum_gap = -mp.inf
    maximum_rho = -mp.inf

    print("=" * 72)
    print("THEOREM 1 — NUMERICAL VERIFICATION")
    print("=" * 72)
    print("Working precision:", mp.mp.dps, "decimal digits")

    for h in h_values:
        for t in t_values:
            value = rho(h, t)
            kernel_tests += 1
            maximum_rho = max(maximum_rho, value)

            assert value < 0, (
                f"Kernel sign failure: h={h}, t={t}, rho={value}"
            )

        for x in x_values:
            gx = G(h, x)

            gap = (
                gx - h / x
                - h * (2-h) / (2*x**2)
            )

            inequality_tests += 1
            maximum_gap = max(maximum_gap, gap)

            assert gap < 0, (
                f"Theorem 1 failure: h={h}, x={x}, gap={gap}"
            )

    print("Kernel sign tests:", kernel_tests)
    print("Inequality tests:", inequality_tests)
    print("Maximum sampled rho:", mp.nstr(maximum_rho, 35))
    print("Maximum inequality gap:", mp.nstr(maximum_gap, 35))
    print("\nNUMERICAL VERIFICATION: PASS")


if __name__ == "__main__":
    verify()
