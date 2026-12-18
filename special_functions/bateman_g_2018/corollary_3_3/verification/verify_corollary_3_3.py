import mpmath as mp

mp.mp.dps = 80


def G(h, x):
    """Generalized Bateman G-function."""
    return mp.digamma((x + h) / 2) - mp.digamma(x / 2)


def verify_corollary():
    h_values = [
        mp.mpf("0.25"),
        mp.mpf("0.5"),
        mp.mpf("1.0"),
        mp.mpf("1.5"),
        mp.mpf("1.75"),
    ]

    x_values = [
        mp.mpf("1e-6"),
        mp.mpf("1e-4"),
        mp.mpf("0.01"),
        mp.mpf("0.1"),
        mp.mpf("1"),
        mp.mpf("10"),
        mp.mpf("100"),
        mp.mpf("1000"),
        mp.mpf("10000"),
    ]

    total_tests = 0
    minimum_difference = mp.inf

    print("=" * 72)
    print("COROLLARY 3.3: NUMERICAL VERIFICATION")
    print("G_h(x) > h/x,  x > 0,  0 < h < 2")
    print("=" * 72)
    print(f"Working precision: {mp.mp.dps} decimal digits")
    print(f"Number of h values: {len(h_values)}")
    print(f"Number of x values per h: {len(x_values)}")
    print()

    for h in h_values:
        for x in x_values:
            difference = G(h, x) - h / x
            total_tests += 1

            if difference <= 0:
                print("FAIL")
                print(f"h = {mp.nstr(h, 20)}")
                print(f"x = {mp.nstr(x, 20)}")
                print(f"G_h(x) - h/x = {mp.nstr(difference, 30)}")
                return False

            minimum_difference = min(minimum_difference, difference)

    print(f"Total tests: {total_tests}")
    print("All tested differences are strictly positive.")
    print(
        "Smallest tested difference:",
        mp.nstr(minimum_difference, 30),
    )
    print("NUMERICAL INEQUALITY CHECK: PASS")
    return True


def verify_asymptotic_coefficients():
    print()
    print("=" * 72)
    print("ASYMPTOTIC COEFFICIENT VERIFICATION")
    print("=" * 72)

    # The first two coefficients predicted by the paper's expansion (23).
    h_values = [
        mp.mpf("0.5"),
        mp.mpf("1.0"),
        mp.mpf("1.5"),
    ]

    for h in h_values:
        first_coefficient = h
        second_coefficient = h * (2 - h) / 2

        print(f"\nh = {mp.nstr(h, 10)}")
        print("Coefficient of 1/x:", mp.nstr(first_coefficient, 30))
        print("Coefficient of 1/x^2:", mp.nstr(second_coefficient, 30))

        print("Scaled remainder coefficient:")
        for x in [mp.mpf("1e3"), mp.mpf("1e4"), mp.mpf("1e5")]:
            scaled = x**2 * (G(h, x) - h / x)
            print(
                f"  x = {mp.nstr(x, 8)}: "
                f"{mp.nstr(scaled, 30)}"
            )

        print(
            "  Predicted limit:",
            mp.nstr(second_coefficient, 30),
        )

    print("\nASYMPTOTIC NUMERICAL CHECK: COMPLETED")


if __name__ == "__main__":
    inequality_passed = verify_corollary()
    verify_asymptotic_coefficients()

    print()
    print("=" * 72)
    print(
        "FINAL RESULT:",
        "PASS" if inequality_passed else "FAIL",
    )
    print("=" * 72)

    if not inequality_passed:
        raise SystemExit(1)
