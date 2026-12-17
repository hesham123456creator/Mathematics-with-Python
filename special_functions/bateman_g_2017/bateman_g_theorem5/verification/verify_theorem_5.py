"""High-precision numerical verification of Bateman G-function Theorem 5."""

import mpmath as mp

mp.mp.dps = 80

X1 = mp.mpf("2.6925094")


def G(x):
    """Bateman's G-function."""
    return mp.digamma((x + 1) / 2) - mp.digamma(x / 2)


def A(x):
    return -2 / (x * (x + 1)) + 1 / x + 1 / (2 * x**2)


def B(x):
    return 2 * G(x) - 2 / (x * (x + 1)) - 1 / x - 1 / (2 * x**2)


def L(x):
    return 1 / mp.expm1(A(x)) - x


def U(x):
    return 1 / mp.expm1(B(x)) - x


def M(mu, x):
    return mp.log1p(1 / (x + mu)) + 2 / (x * (x + 1))


def verify_point(x):
    lower = L(x)
    upper = U(x)
    mu = (lower + upper) / 2

    reference_error = abs(G(x) - 1 / x - 1 / (2 * x**2))
    approximation_error = abs(G(x) - M(mu, x))
    margin = reference_error - approximation_error

    assert x > X1
    assert 1 < lower < mu < upper < 4 / (mp.e**2 - 4)
    assert approximation_error < reference_error

    return mu, approximation_error, reference_error, margin


def main():
    test_values = ["2.7", "3", "5", "10", "100"]

    print("THEOREM 5 — HIGH-PRECISION VERIFICATION")
    print("=" * 110)
    print("Working precision:", mp.mp.dps, "decimal digits")
    print("Upper interval bound:", mp.nstr(4 / (mp.e**2 - 4), 30))
    print()

    for value in test_values:
        x = mp.mpf(value)
        mu, error, reference, margin = verify_point(x)

        print(f"x = {value}")
        print("  L(x)             =", mp.nstr(L(x), 30))
        print("  mu midpoint      =", mp.nstr(mu, 30))
        print("  U(x)             =", mp.nstr(U(x), 30))
        print("  |e_mu(x)|        =", mp.nstr(error, 20))
        print("  |a(x)|           =", mp.nstr(reference, 20))
        print("  margin           =", mp.nstr(margin, 20))
        print("  PASS")
        print()

    print("ALL NUMERICAL TESTS PASSED.")


if __name__ == "__main__":
    main()
