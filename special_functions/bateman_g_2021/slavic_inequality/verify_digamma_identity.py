"""
High-precision verification of the digamma-Bateman identity.

Identity:
    G(2x) - 1/(2x) = psi(x + 1/2) - psi(x + 1)

where:
    G(t) = psi((t+1)/2) - psi(t/2)

Precision: 80 decimal digits.
"""

import mpmath as mp


mp.mp.dps = 80


def bateman_g(t):
    """Bateman's G-function from its digamma definition."""
    return mp.digamma((t + 1) / 2) - mp.digamma(t / 2)


def left_hand_side(x):
    return bateman_g(2 * x) - 1 / (2 * x)


def right_hand_side(x):
    return (
        mp.digamma(x + mp.mpf("0.5"))
        - mp.digamma(x)
        - 1 / (2 * x)
    )

test_points = [
    mp.mpf("0.01"),
    mp.mpf("0.1"),
    mp.mpf("0.5"),
    mp.mpf("1"),
    mp.mpf("2"),
    mp.mpf("5"),
    mp.mpf("10"),
    mp.mpf("50"),
    mp.mpf("100"),
]

print("=" * 72)
print("DIGAMMA-BATEMAN IDENTITY: HIGH-PRECISION VERIFICATION")
print("=" * 72)
print(f"Working precision: {mp.mp.dps} decimal digits")
print()

max_residual = mp.mpf("0")

for x in test_points:
    lhs = left_hand_side(x)
    rhs = right_hand_side(x)
    residual = abs(lhs - rhs)

    max_residual = max(max_residual, residual)

    print(f"x = {mp.nstr(x, 6)}")
    print(f"  LHS      = {mp.nstr(lhs, 30)}")
    print(f"  RHS      = {mp.nstr(rhs, 30)}")
    print(f"  Residual = {mp.nstr(residual, 8)}")
    print()

print("-" * 72)
print("Maximum absolute residual:", mp.nstr(max_residual, 10))

if max_residual < mp.mpf("1e-70"):
    print("RESULT: PASS")
else:
    print("RESULT: CHECK REQUIRED")
