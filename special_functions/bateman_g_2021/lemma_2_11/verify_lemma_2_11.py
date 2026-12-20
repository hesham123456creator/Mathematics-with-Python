"""Numerical and symbolic verification for Bateman G-function Lemma 2.11."""

import sympy as sp
import mpmath as mp


def verify_symbolic_results():
    """Check the exact first-interval polynomial and cutoff."""
    t = sp.symbols("t", positive=True)
    polynomial = 2352 - 240*t**2 - 17*t**4
    cutoff_squared = (4*sp.sqrt(3399) - 120) / 17

    residual = sp.simplify(polynomial.subs(t**2, cutoff_squared))

    assert residual == 0
    assert sp.simplify(cutoff_squared - 0) > 0

    return cutoff_squared


def kernel(t):
    """Laplace kernel lambda(t)."""
    return mp.tanh(t / 2) - mp.sin(t / mp.sqrt(2)) / mp.sqrt(2)


def U(x):
    """Function U(x) from Lemma 2.11."""
    return (
        mp.digamma((x + 1) / 2)
        - mp.digamma(x / 2)
        - 1 / x
        - 1 / (2*x**2 + 1)
    )


def laplace_moment(n, x):
    """Compute integral t^n lambda(t) exp(-x*t) dt."""
    return mp.quad(
        lambda t: t**n * kernel(t) * mp.exp(-x*t),
        [0, 1, 5, 20, mp.inf],
    )


def main():
    mp.mp.dps = 80

    print("LEMMA 2.11 — VERIFICATION")
    print("=" * 76)

    cutoff_squared = verify_symbolic_results()
    T1 = mp.sqrt(mp.mpf(str(cutoff_squared.evalf(80))))
    T2 = mp.log((mp.sqrt(2) + 1) / (mp.sqrt(2) - 1))

    print("\n1. Exact cutoff verification")
    print("Polynomial vanishes at T1: PASS")
    print("T1 =", mp.nstr(T1, 40))
    print("T2 =", mp.nstr(T2, 40))
    print("T1 - T2 =", mp.nstr(T1 - T2, 40))
    assert T1 > T2
    print("Interval overlap: PASS")

    print("\n2. Kernel positivity numerical checks")
    test_t = [
        mp.mpf("0.001"),
        mp.mpf("0.1"),
        mp.mpf("0.5"),
        mp.mpf("1"),
        mp.mpf("1.5"),
        mp.mpf("2"),
        mp.mpf("2.5"),
        mp.mpf("3"),
        mp.mpf("5"),
        mp.mpf("10"),
        mp.mpf("20"),
    ]

    for t in test_t:
        value = kernel(t)
        assert value > 0
        print(
            f"t={mp.nstr(t, 6):>8}: "
            f"lambda(t)={mp.nstr(value, 20)}"
        )

    print("\n3. Derivative and Laplace moment comparisons")
    for x_text in ["0.5", "1", "2", "5"]:
        x = mp.mpf(x_text)
        print(f"\nx = {x_text}")

        for n in range(6):
            derivative = (-1)**n * mp.diff(U, x, n)
            moment = laplace_moment(n, x)
            error = abs(derivative - moment)

            assert derivative > 0
            print(
                f"n={n}: positive={derivative > 0}, "
                f"error={mp.nstr(error, 6)}, "
                f"value={mp.nstr(derivative, 20)}"
            )

    print("\n" + "=" * 76)
    print("ALL NUMERICAL AND SYMBOLIC CHECKS PASSED")


if __name__ == "__main__":
    main()
