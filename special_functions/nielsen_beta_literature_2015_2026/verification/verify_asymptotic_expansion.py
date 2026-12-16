"""
Numerical investigation of the asymptotic expansion in Lemma 2.1.

This is a numerical diagnostic, not an analytical proof.
"""

import mpmath as mp
from sympy import bernoulli, Rational


def coefficient(k):
    return Rational(2**(2 * k) - 1) * bernoulli(2 * k) / (2 * k)


def asymptotic_sum(x, n):
    total = mp.mpf(1) / (2 * x)

    for k in range(1, n + 1):
        ck = mp.mpf(str(coefficient(k)))
        total += ck / x**(2 * k)

    return total


def main():
    mp.mp.dps = 80

    x_values = [10, 20, 50, 100, 200]
    truncation_orders = [1, 2, 3, 4, 5]

    print("NUMERICAL ASYMPTOTIC EXPANSION VERIFICATION")
    print("=" * 75)
    print("Errors: E_N(x) = |beta(x) - S_N(x)|")
    print()

    for x_value in x_values:
        x = mp.mpf(x_value)
        beta_exact = (
            mp.digamma((x + 1) / 2)
            - mp.digamma(x / 2)
        ) / 2

        print(f"x = {x_value}")
        print(f"beta(x) = {mp.nstr(beta_exact, 30)}")

        for n in truncation_orders:
            approximation = asymptotic_sum(x, n)
            error = abs(beta_exact - approximation)

            print(
                f"  N = {n}: "
                f"S_N = {mp.nstr(approximation, 25)}, "
                f"E_N = {mp.nstr(error, 8)}"
            )

        print("-" * 75)


if __name__ == "__main__":
    main()
