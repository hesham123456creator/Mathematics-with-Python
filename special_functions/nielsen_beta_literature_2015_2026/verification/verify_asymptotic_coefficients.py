"""
Exact verification of the asymptotic coefficients in Lemma 2.1.

Source:
Mahmoud and Agarwal (2016), Bounds for Bateman's G-function
and its applications, Lemma 2.1.

Normalization:
    G(x) = 2 * beta(x)

Therefore:
    beta(x) ~ 1/(2*x) + sum(c_k / x**(2*k))

where:
    c_k = (2**(2*k) - 1) * B_(2*k) / (2*k)
"""

from sympy import bernoulli, Rational, simplify


def beta_asymptotic_coefficient(k):
    """Return the exact coefficient of x^(-2k)."""
    if not isinstance(k, int) or k < 1:
        raise ValueError("k must be a positive integer.")

    return simplify(
        (2**(2 * k) - 1) * bernoulli(2 * k) / (2 * k)
    )


def main():
    expected = [
        Rational(1, 4),
        Rational(-1, 8),
        Rational(1, 4),
        Rational(-17, 16),
        Rational(341, 44),
    ]

    print("EXACT ASYMPTOTIC COEFFICIENT VERIFICATION")
    print("=" * 55)

    all_passed = True

    for k, expected_value in enumerate(expected, start=1):
        computed = beta_asymptotic_coefficient(k)
        passed = simplify(computed - expected_value) == 0
        all_passed = all_passed and passed

        print(
            f"k = {k}: c_k = {computed}; "
            f"expected = {expected_value}; "
            f"{'PASS' if passed else 'FAIL'}"
        )

    print("=" * 55)
    print(
        "FINAL RESULT:",
        "ALL COEFFICIENTS VERIFIED EXACTLY"
        if all_passed
        else "VERIFICATION FAILED",
    )

    if not all_passed:
        raise AssertionError("An asymptotic coefficient is incorrect.")


if __name__ == "__main__":
    main()
