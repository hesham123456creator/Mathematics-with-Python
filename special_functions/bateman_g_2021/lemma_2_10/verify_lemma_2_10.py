import mpmath as mp


mp.mp.dps = 80


def bateman_g(x):
    """Bateman's G-function."""
    return mp.digamma((x + 1) / 2) - mp.digamma(x / 2)


def q_function(x):
    """Auxiliary function from Lemma 2.10."""
    h = bateman_g(x) - 1 / x
    return 1 / h - 2 * x**2


def verify_point(x):
    """Check the two inequalities and 0 < q(x) < 1."""
    h = bateman_g(x) - 1 / x
    lower = 1 / (2 * x**2 + 1)
    upper = 1 / (2 * x**2)
    q = q_function(x)

    return {
        "x": x,
        "lower_margin": h - lower,
        "upper_margin": upper - h,
        "q": q,
        "inequality_pass": lower < h < upper,
        "q_pass": 0 < q < 1,
    }


def main():
    test_points = [
        mp.mpf("0.001"),
        mp.mpf("0.01"),
        mp.mpf("0.1"),
        mp.mpf("0.5"),
        mp.mpf("1"),
        mp.mpf("2"),
        mp.mpf("5"),
        mp.mpf("10"),
        mp.mpf("20"),
        mp.mpf("100"),
        mp.mpf("1000"),
    ]

    print("LEMMA 2.10 — HIGH-PRECISION NUMERICAL VERIFICATION")
    print(f"Working precision: {mp.mp.dps} decimal digits")
    print("-" * 100)

    all_passed = True

    for x in test_points:
        result = verify_point(x)
        passed = result["inequality_pass"] and result["q_pass"]
        all_passed = all_passed and passed

        print(f"x = {mp.nstr(x, 8)}")
        print(f"  lower margin = {mp.nstr(result['lower_margin'], 12)}")
        print(f"  upper margin = {mp.nstr(result['upper_margin'], 12)}")
        print(f"  q(x)         = {mp.nstr(result['q'], 12)}")
        print(f"  status       = {'PASS' if passed else 'FAIL'}")

    print("-" * 100)

    # Endpoint behavior: q(x) -> 0 as x -> 0+.
    print("Near-origin behavior:")
    for x in [mp.mpf("1e-4"), mp.mpf("1e-6"), mp.mpf("1e-8")]:
        print(f"  q({mp.nstr(x, 4)}) = {mp.nstr(q_function(x), 15)}")

    # Endpoint behavior: q(x) -> 1 as x -> infinity.
    print("\nLarge-x behavior:")
    for x in [mp.mpf("1e2"), mp.mpf("1e3"), mp.mpf("1e4")]:
        print(f"  q({mp.nstr(x, 4)}) = {mp.nstr(q_function(x), 15)}")

    print("-" * 100)
    print("FINAL RESULT:", "PASS" if all_passed else "FAIL")


if __name__ == "__main__":
    main()
