"""Exact verification of coefficient positivity in Lemma 2.3."""

import sympy as sp


def coefficient_ratio(k: int, s: int, m: int):
    """Return the exact ratio Q_{s,k,m}."""

    numerator = (
        (2 ** (4 * k - 2) - 1)
        * (4 * k)
        * (4 * k - 1)
        * abs(sp.bernoulli(4 * k - 2))
    )

    denominator = (
        (2 ** (4 * k) - 1)
        * abs(sp.bernoulli(4 * k))
        * (s + 4 * (m - k) + 3)
        * (s + 4 * (m - k) + 4)
    )

    return sp.factor(numerator / denominator)


def verify():
    print("=" * 70)
    print("LEMMA 2.3 — CORRECTED POSITIVE COEFFICIENT VERIFICATION")
    print("=" * 70)

    tested = 0
    exceptional_cases = 0
    maximum_ratio = sp.Integer(0)

    for m in range(1, 11):
        for k in range(1, m + 1):
            for s in range(0, 21):

                Q = coefficient_ratio(k, s, m)

                assert Q > 0

                if k == 1:
                    expected = sp.Rational(
                        12, (s + 4 * m - 1) * (s + 4 * m)
                    )
                    assert Q == expected
                    assert Q <= 1

                    if Q == 1:
                        assert (m, s) == (1, 0)
                        exceptional_cases += 1
                    else:
                        assert 1 - Q > 0

                else:
                    # pi < 22/7 gives
                    # (pi^2 + 1)/12 < 533/588.
                    assert Q < sp.Rational(533, 588)
                    assert 1 - Q > 0

                maximum_ratio = max(maximum_ratio, Q)
                tested += 1

    print(f"Tested triples (m,k,s): {tested}")
    print("Range: m=1,...,10; k=1,...,m; s=0,...,20")
    print("All ratios Q are positive: PASS")
    print("k=1 special case Q <= 1: PASS")
    print("k >= 2 rational upper bound: PASS")
    print("All coefficient factors 1-Q are nonnegative: PASS")
    print(f"Exceptional equality cases: {exceptional_cases}")

    print("\nRational upper bound for k >= 2:")
    print("533/588 =", sp.N(sp.Rational(533, 588), 20))

    print("\nLargest tested ratio:")
    print("Q_max =", sp.N(maximum_ratio, 20))

    print("\nEXACT FINITE-RANGE VERIFICATION: PASS")


if __name__ == "__main__":
    verify()
