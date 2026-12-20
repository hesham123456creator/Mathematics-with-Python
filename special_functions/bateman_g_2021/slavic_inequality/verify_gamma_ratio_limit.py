"""
High-precision numerical verification of the gamma-ratio limit.

Theoretical result:
    sqrt(x) * Gamma(x + 1/2) / Gamma(x + 1) -> 1

The first asymptotic correction is:
    sqrt(x) * Gamma(x + 1/2) / Gamma(x + 1)
    = 1 - 1/(8x) + O(x^(-2)).

Precision: 80 decimal digits.
"""

import mpmath as mp

mp.mp.dps = 80


def normalized_gamma_ratio(x):
    return (
        mp.sqrt(x)
        * mp.gamma(x + mp.mpf("0.5"))
        / mp.gamma(x + 1)
    )


test_points = [
    mp.mpf("10"),
    mp.mpf("100"),
    mp.mpf("1000"),
    mp.mpf("10000"),
    mp.mpf("100000"),
]

print("=" * 76)
print("GAMMA-RATIO ASYMPTOTIC VERIFICATION")
print("=" * 76)
print(f"Working precision: {mp.mp.dps} decimal digits\n")

print("       x          Normalized ratio          x*(ratio - 1)")
print("-" * 76)

for x in test_points:
    ratio = normalized_gamma_ratio(x)
    scaled_error = x * (ratio - 1)

    print(
        f"{mp.nstr(x, 8):>10}"
        f"   {mp.nstr(ratio, 30):>32}"
        f"   {mp.nstr(scaled_error, 20):>24}"
    )

print("\nTheoretical limits:")
print("  Normalized ratio -> 1")
print("  x*(ratio - 1)    -> -1/8")
print("=" * 76)
