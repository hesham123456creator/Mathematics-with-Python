
"""Exact verification of the corrected normalized coefficient formula."""

import sympy as sp


def direct_coefficient(m, n):
    result = sp.Integer(0)

    for k in range(1, 2*m):
        a_k = (
            2 * (2**(2*k) - 1) * sp.bernoulli(2*k)
            / sp.factorial(2*k)
        )
        result += a_k / sp.factorial(n - 2*k + 1)

    result -= sp.Rational(1, sp.factorial(n))
    return sp.simplify(result)


def normalized_coefficient(m, n):
    result = sp.Integer(-1)

    for k in range(1, 2*m):
        term = (
            sp.Rational(2**(2*k) - 1, k)
            * abs(sp.bernoulli(2*k))
            * sp.binomial(n, 2*k - 1)
        )
        result += (-1)**(k + 1) * term

    return sp.simplify(result / sp.factorial(n))


def verify():
    print("CORRECTED NORMALIZED COEFFICIENT VERIFICATION")
    print("=" * 55)

    all_passed = True

    for m in range(1, 9):
        for n in range(4*m - 1, 4*m + 15):
            direct = direct_coefficient(m, n)
            normalized = normalized_coefficient(m, n)

            if direct != normalized:
                print(f"FAIL: m={m}, n={n}")
                print("Direct:    ", direct)
                print("Normalized:", normalized)
                all_passed = False
                break

        if all_passed:
            print(f"m={m}: PASS")

    print("=" * 55)
    print("FINAL RESULT:", "PASS" if all_passed else "FAIL")


if __name__ == "__main__":
    verify()
