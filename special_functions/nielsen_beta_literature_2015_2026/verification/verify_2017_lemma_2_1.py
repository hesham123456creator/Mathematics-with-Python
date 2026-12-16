import mpmath as mp

mp.mp.dps = 80


def beta(x):
    """Ordinary Nielsen beta function."""
    return (
        mp.digamma((x + 1) / 2)
        - mp.digamma(x / 2)
    ) / 2


def lower_bound(x):
    return (
        mp.log1p(1 / (x + 2)) / 2
        + 1 / (x * (x + 1))
    )


def upper_bound(x):
    return (
        mp.log1p(1 / (x + 1)) / 2
        + 1 / (x * (x + 1))
    )


def main():
    print("=" * 78)
    print("2017 PAPER: LEMMA 2.1 — NUMERICAL VERIFICATION")
    print("Normalization: G(x) = 2 beta(x)")
    print("=" * 78)

    points = [
        mp.power(10, -k) for k in range(1, 13)
    ]
    points += [
        mp.mpf("0.1") + mp.mpf(i) / 10
        for i in range(1, 100)
    ]
    points += [
        mp.power(10, k) for k in range(1, 13)
    ]

    min_lower_gap = mp.inf
    min_upper_gap = mp.inf
    failures = 0

    for x in points:
        b = beta(x)
        dl = b - lower_bound(x)
        du = upper_bound(x) - b

        min_lower_gap = min(min_lower_gap, dl)
        min_upper_gap = min(min_upper_gap, du)

        if not (dl > 0 and du > 0):
            failures += 1
            print("FAIL at x =", mp.nstr(x, 20))
            print("Lower gap =", mp.nstr(dl, 30))
            print("Upper gap =", mp.nstr(du, 30))

    print("\nNumber of test points:", len(points))
    print("Precision:", mp.mp.dps, "decimal digits")
    print("Minimum lower gap:", mp.nstr(min_lower_gap, 30))
    print("Minimum upper gap:", mp.nstr(min_upper_gap, 30))
    print("Failures:", failures)

    if failures == 0:
        print("\nPASS: Both inequalities hold at every test point.")
    else:
        print("\nFAIL: At least one inequality was violated.")

    print("=" * 78)


if __name__ == "__main__":
    main()
