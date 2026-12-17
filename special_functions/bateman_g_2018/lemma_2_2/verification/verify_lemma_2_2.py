"""High-precision numerical verification of Lemma 2.2."""

import mpmath as mp

mp.mp.dps = 50


def G(h, x):
    """Generalized Bateman G-function."""
    h = mp.mpf(h)
    x = mp.mpf(x)
    return mp.digamma((x + h) / 2) - mp.digamma(x / 2)


tests = [
    ("0.5", "0.7", 2),
    ("1.0", "1.3", 3),
    ("1.5", "2.0", 4),
    ("1.9", "0.25", 5),
]

print("VERIFICATION OF LEMMA 2.2")
print("=" * 65)
print("Working precision:", mp.mp.dps, "decimal digits")

for h_str, x_str, m in tests:
    h = mp.mpf(h_str)
    x = mp.mpf(x_str)

    lhs = G(h, m * x)

    rhs = sum(
        G(h / m, x + mp.mpf(2) * r / m)
        for r in range(m)
    ) / m

    error = abs(lhs - rhs)

    print("\nh =", h, "x =", x, "m =", m)
    print("LHS   =", mp.nstr(lhs, 35))
    print("RHS   =", mp.nstr(rhs, 35))
    print("Error =", mp.nstr(error, 8))

    assert error < mp.mpf("1e-45")

print("\n" + "=" * 65)
print("PASS: All four numerical tests.")
