"""
Numerical investigation of complete monotonicity.

Based on Lemma 2.2 of Mahmoud and Agarwal (2016).

Both assertions are investigated:
1. beta(x) - a/(2x), a <= 1.
2. beta(x) - a/(2x**r), a < 0, integer r >= 2.

Numerical evidence only; analytical proofs are documented separately.
"""

import mpmath as mp


def nielsen_beta(x):
    return (
        mp.digamma((x + 1) / 2)
        - mp.digamma(x / 2)
    ) / 2


def f_a(x, a):
    return nielsen_beta(x) - a / (2 * x)


def f_ar(x, a, r):
    return nielsen_beta(x) - a / (2 * x**r)


def verify_values(function, parameters, points, max_order=6):
    all_positive = True

    for x in points:
        print(f"\nx = {mp.nstr(x, 8)}")

        for n in range(max_order + 1):
            derivative = mp.diff(
                lambda t: function(t, *parameters), x, n
            )
            signed_derivative = (-1)**n * derivative

            is_positive = signed_derivative > 0
            all_positive = all_positive and is_positive

            status = "PASS" if is_positive else "FAIL"

            print(
                f"n = {n}: "
                f"{mp.nstr(signed_derivative, 20)} "
                f"[{status}]"
            )

    return all_positive


def main():
    mp.mp.dps = 50

    points = [
        mp.mpf("0.1"),
        mp.mpf("0.5"),
        mp.mpf("1"),
        mp.mpf("2"),
        mp.mpf("5"),
        mp.mpf("10"),
    ]

    print("COMPLETE MONOTONICITY INVESTIGATION")
    print("=" * 75)

    print("\nFIRST ASSERTION: beta(x) - a/(2x)")
    print("=" * 75)

    first_pass = True

    for a in [1, 0.5, -1]:
        print(f"\nTesting a = {a}")
        result = verify_values(f_a, (mp.mpf(a),), points)
        print(f"\nResult for a = {a}: {'PASS' if result else 'FAIL'}")
        first_pass = first_pass and result

    print("\nSECOND ASSERTION: beta(x) - a/(2x^r)")
    print("=" * 75)

    second_pass = True

    for r in [2, 3, 4]:
        for a in [mp.mpf("-0.5"), mp.mpf("-1"), mp.mpf("-2")]:
            print(f"\nTesting a = {a}, r = {r}")
            result = verify_values(f_ar, (a, r), points)
            print(
                f"\nResult for a = {a}, r = {r}: "
                f"{'PASS' if result else 'FAIL'}"
            )
            second_pass = second_pass and result

    print("\n" + "=" * 75)
    print("FINAL SUMMARY")
    print("=" * 75)
    print(f"First assertion:  {'PASS' if first_pass else 'FAIL'}")
    print(f"Second assertion: {'PASS' if second_pass else 'FAIL'}")
    print("\nNumerical evidence only; analytical proofs are separate.")


if __name__ == "__main__":
    main()
