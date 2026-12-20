"""Exact Taylor-coefficient verification for Lemma 2.3.

Checks the cancellation of the coefficients of phi_m(t)
through degree 4m, using exact SymPy arithmetic.
"""

from pathlib import Path

import sympy as sp


OUTPUT_DIR = Path(__file__).resolve().parent
t = sp.symbols("t")


def kernel_coefficient(n: int, m: int) -> sp.Expr:
    """Return the exact coefficient of t**n in phi_m(t)."""

    coefficient = sp.Rational(1, sp.factorial(n)) if n >= 1 else sp.Integer(0)

    for k in range(1, 2 * m + 1):
        q = 2 * k - 1

        bernoulli_coefficient = (
            2 * (2 ** (2 * k) - 1) * sp.bernoulli(2 * k)
            / sp.factorial(2 * k)
        )

        if n >= q:
            exponential_factor = sp.Rational(
                1, sp.factorial(n - q)
            )

            if n == q:
                exponential_factor += 1

            coefficient -= bernoulli_coefficient * exponential_factor

    return sp.simplify(coefficient)


def verify_kernel(m: int) -> None:
    """Verify exact cancellation through degree 4m."""

    print("=" * 65)
    print(f"LEMMA 2.3 — EXACT KERNEL COEFFICIENT VERIFICATION")
    print(f"m = {m}")
    print("=" * 65)

    coefficients = [
        kernel_coefficient(n, m)
        for n in range(0, 4 * m + 1)
    ]

    for n, coefficient in enumerate(coefficients):
        assert coefficient == 0, (
            f"Cancellation failed: coefficient of t^{n} = "
            f"{coefficient}"
        )

    print(f"PASS: All coefficients of degrees 0,...,{4*m} are zero.")

    first_coefficient = kernel_coefficient(4 * m + 1, m)

    print(f"\nFirst potentially nonzero coefficient:")
    print(f"[t^{4*m+1}] phi_m(t) =", first_coefficient)

    assert first_coefficient != 0

    print("\nExact symbolic verification: PASS")


def main():
    for m in range(1, 6):
        verify_kernel(m)

    print("\nALL TESTS PASSED.")


if __name__ == "__main__":
    main()
