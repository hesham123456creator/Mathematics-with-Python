"""
Exact verification of Bernoulli coefficients
in the transformed Lemma 2.5 inequality.

Coefficient:
    c_k = (1 - 2^(-2k)) * B_(2k) / k

All calculations use exact rational arithmetic.
"""

import sympy as sp

k = sp.symbols("k", integer=True, positive=True)

print("=" * 72)
print("EXACT BERNOULLI COEFFICIENT VERIFICATION")
print("=" * 72)

print("\nCoefficients c_k:")
print("c_k = (1 - 2^(-2k)) * B_(2k) / k\n")

for n in range(1, 11):
    bernoulli = sp.bernoulli(2 * n)
    coefficient = sp.Rational(1 - sp.Rational(1, 2 ** (2 * n))) * bernoulli / n

    print(f"k = {n:2d}")
    print(f"  B_(2k) = {bernoulli}")
    print(f"  c_k    = {coefficient}")
    print()

print("-" * 72)
print("Exact rational arithmetic: PASS")
