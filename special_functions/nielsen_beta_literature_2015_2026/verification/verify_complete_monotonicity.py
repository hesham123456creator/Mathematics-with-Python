"""
Numerical investigation of complete monotonicity.

Based on Lemma 2.2 of Mahmoud and Agarwal (2016).
"""

import mpmath as mp


def f_a(x, a):
    beta = (
        mp.digamma((x + 1) / 2)
        - mp.digamma(x / 2)
    ) / 2

    return beta - a / (2 * x)


def verify_case(a, points, max_order=6):
    print(f"\nTesting a = {a}")
    print("-" * 65)

    for x in points:
        print(f"\nx = {x}")

        for n in range(max_order + 1):
            derivative = mp.diff(
                lambda t: f_a(t, a), x, n
            )

            signed_derivative = (-1)**n * derivative

            print(
                f"n = {n}: "
                f"{mp.nstr(signed_derivative, 25)}"
            )

            if signed_derivative <= 0:
                print("WARNING: Nonpositive value detected!")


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
    print("=" * 65)

    verify_case(a=1, points=points)

    verify_case(a=0.5, points=points)

    verify_case(a=-1, points=points)

    print("\nInvestigation completed.")
    print("Numerical evidence only; not a proof.")


if __name__ == "__main__":
    main()
