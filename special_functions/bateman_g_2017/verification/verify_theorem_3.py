import mpmath as mp

mp.mp.dps = 80


def G(x):
    """Bateman's G-function: G(x) = 2 beta(x)."""
    return mp.digamma((x + 1) / 2) - mp.digamma(x / 2)


def M(mu, x):
    """Approximation family from Mahmoud et al. (2017)."""
    return mp.log1p(1 / (x + mu)) + 2 / (x * (x + 1))


def error_bound(x):
    return mp.log1p(1 / ((x + 1) * (x + 3)))


def main():
    mus = [
        mp.mpf(1),
        mp.mpf("1.25"),
        mp.mpf("1.5"),
        mp.mpf("1.75"),
        mp.mpf(2),
    ]

    xs = [
        mp.mpf("0.01"),
        mp.mpf("0.1"),
        mp.mpf("0.5"),
        mp.mpf(1),
        mp.mpf(2),
        mp.mpf(5),
        mp.mpf(10),
        mp.mpf(20),
        mp.mpf(100),
        mp.mpf(1000),
        mp.mpf(10000),
    ]

    max_ratio = mp.mpf(0)
    min_scaled_error = mp.inf
    max_scaled_error = mp.mpf(0)
    tests = 0

    print("=" * 75)
    print("THEOREM 3 — NUMERICAL VERIFICATION")
    print("Mahmoud, Talat and Moustafa (2017)")
    print("=" * 75)
    print(f"Precision: {mp.mp.dps} decimal digits")
    print("Normalization: G(x) = 2 beta(x)")
    print("\nTesting |G(x)-M(mu,x)| <= error_bound(x)")
    print("-" * 75)

    for mu in mus:
        print(f"\nmu = {mp.nstr(mu, 5)}")
        print(
            f"{'x':>12} {'absolute error':>22} "
            f"{'bound':>22} {'ratio':>12}"
        )

        for x in xs:
            err = abs(G(x) - M(mu, x))
            bound = error_bound(x)
            ratio = err / bound

            assert err <= bound

            max_ratio = max(max_ratio, ratio)
            scaled = x**2 * err
            min_scaled_error = min(min_scaled_error, scaled)
            max_scaled_error = max(max_scaled_error, scaled)
            tests += 1

            print(
                f"{mp.nstr(x, 5):>12} "
                f"{mp.nstr(err, 10):>22} "
                f"{mp.nstr(bound, 10):>22} "
                f"{mp.nstr(ratio, 8):>12}"
            )

    print("\n" + "=" * 75)
    print(f"Number of tests: {tests}")
    print(f"Maximum error/bound ratio: {mp.nstr(max_ratio, 15)}")
    print(
        "Minimum x^2 * error:",
        mp.nstr(min_scaled_error, 15)
    )
    print(
        "Maximum x^2 * error:",
        mp.nstr(max_scaled_error, 15)
    )
    print("THEOREM 3 NUMERICAL VERIFICATION: PASS")
    print("=" * 75)


if __name__ == "__main__":
    main()
