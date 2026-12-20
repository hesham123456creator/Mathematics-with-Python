
"""Exact tail-coefficient sign study for Bateman G-function Lemma 2.4."""

import sympy as sp

def kernel_coefficient(m, n):
    coefficient = sp.Integer(0)

    for k in range(1, 2*m):
        a_k = (
            2 * (2**(2*k) - 1) * sp.bernoulli(2*k)
            / sp.factorial(2*k)
        )
        power = 2*k - 1

        if n == power:
            coefficient += a_k

        if n >= power:
            coefficient += a_k / sp.factorial(n - power)

    if n >= 1:
        coefficient -= sp.Rational(1, sp.factorial(n))

    return sp.factor(coefficient)


def verify():
    print("LEMMA 2.4: EXACT TAIL-COEFFICIENT SIGN STUDY")
    print("=" * 60)

    all_passed = True

    for m in range(1, 9):
        start = 4*m - 1
        stop = 12*m + 20

        coefficients = [
            kernel_coefficient(m, n)
            for n in range(start, stop + 1)
        ]

        positive = all(c > 0 for c in coefficients)

        print(f"\nm = {m}")
        print(f"  Tested degrees: {start},...,{stop}")
        print(f"  Number of coefficients: {len(coefficients)}")
        print(f"  All strictly positive: {'PASS' if positive else 'FAIL'}")
        print(f"  First coefficient: {coefficients[0]}")
        print(f"  Last coefficient:  {coefficients[-1]}")

        if not positive:
            all_passed = False
            for n, c in zip(range(start, stop + 1), coefficients):
                if c <= 0:
                    print(f"  First failure: n={n}, coefficient={c}")
                    break

    print("\n" + "=" * 60)
    print("FINITE-TEST RESULT:", "PASS" if all_passed else "FAIL")
    print("Note: this is not yet a proof for all degrees.")


if __name__ == "__main__":
    verify()
