
"""Numerical checks supporting the analytical proof of 2017 Theorem 4.

This is a numerical diagnostic, not a proof over the continuum y > 2.
Requires: mpmath
"""

import mpmath as mp

mp.mp.dps = 60


def G(y):
    return mp.digamma((y + 1) / 2) - mp.digamma(y / 2)


def G_prime(y):
    return (
        mp.polygamma(1, (y + 1) / 2)
        - mp.polygamma(1, y / 2)
    ) / 2


def G_double_prime(y):
    return (
        mp.polygamma(2, (y + 1) / 2)
        - mp.polygamma(2, y / 2)
    ) / 4


def h_from_G_argument(y):
    return 1 / mp.expm1(G(y))


def q(x):
    return h_from_G_argument(x + 2) - x


def B(y):
    return G_prime(y) ** 2 * mp.coth(G(y) / 2) - G_double_prime(y)


def C(y):
    return 2 * G_prime(y) ** 2 / G(y) - G_double_prime(y)


def h_second_from_G_argument(y):
    return (
        mp.exp(G(y))
        / (mp.expm1(G(y)) ** 2)
        * B(y)
    )


print("THEOREM 4 — CONVEXITY AND q(x) NUMERICAL DIAGNOSTICS")
print("=" * 78)
print(f"Working precision: {mp.mp.dps} decimal digits")

print("\nPointwise values")
print(f"{'y':>8} {'B(y)':>25} {'C(y)':>25} {'h″(y-2)':>25}")
print("-" * 78)

for y in [mp.mpf(2), 3, 5, 10, 20, 100]:
    print(
        f"{mp.nstr(y, 6):>8} "
        f"{mp.nstr(B(y), 16):>25} "
        f"{mp.nstr(C(y), 16):>25} "
        f"{mp.nstr(h_second_from_G_argument(y), 16):>25}"
    )

# Geometric mesh over a finite interval.
# This is only a numerical diagnostic.
points = [
    mp.mpf(2) * mp.mpf(4001) ** (mp.mpf(k) / 1999)
    for k in range(2000)
]

b_values = [B(y) for y in points]
c_values = [C(y) for y in points]

print("\nFINITE-GRID DIAGNOSTIC")
print("-" * 78)
print(f"Number of points: {len(points)}")
print(
    f"Interval: [{mp.nstr(points[0], 8)}, "
    f"{mp.nstr(points[-1], 8)}]"
)
print(f"Minimum sampled B(y): {mp.nstr(min(b_values), 22)}")
print(f"Minimum sampled C(y): {mp.nstr(min(c_values), 22)}")
print(
    "B(y) positive at every sampled point: "
    f"{all(v > 0 for v in b_values)}"
)
print(
    "C(y) nonnegative at every sampled point: "
    f"{all(v >= 0 for v in c_values)}"
)

q0 = 4 / (mp.e**2 - 4)

print("\nq(x) AND ENDPOINT DIAGNOSTICS")
print("-" * 78)
print(f"4/(e^2-4) = {mp.nstr(q0, 30)}")
print(f"q(1e-8)   = {mp.nstr(q(mp.mpf('1e-8')), 30)}")
print(f"q(1)      = {mp.nstr(q(mp.mpf(1)), 30)}")
print(f"q(10)     = {mp.nstr(q(mp.mpf(10)), 30)}")
print(f"q(1000)   = {mp.nstr(q(mp.mpf(1000)), 30)}")

print(
    "\nReminder: finite-grid positivity is numerical evidence, "
    "not a continuum proof."
)
