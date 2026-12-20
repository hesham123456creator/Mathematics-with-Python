"""Numerical complete-monotonicity verification for Lemma 2.3."""

from pathlib import Path

import mpmath as mp


OUTPUT_DIR = Path(__file__).resolve().parent
mp.mp.dps = 80

M_VALUES = [1, 2, 3]
X_VALUES = [
    mp.mpf("0.5"),
    mp.mpf("1.0"),
    mp.mpf("2.0"),
    mp.mpf("5.0"),
    mp.mpf("10.0"),
]
R_VALUES = range(0, 9)


def kernel_phi(t, m):
    """Evaluate the kernel phi_m(t)."""

    polynomial = mp.mpf("0")

    for k in range(1, 2 * m + 1):
        coefficient = (
            2 * (mp.power(2, 2 * k) - 1)
            * mp.bernoulli(2 * k)
            / mp.factorial(2 * k)
        )
        polynomial += coefficient * t ** (2 * k - 1)

    return mp.exp(t) - 1 - (1 + mp.exp(t)) * polynomial


def signed_derivative_integral(x, m, r):
    """Evaluate (-1)^r F^(r)(x) from the integral formula."""

    def integrand(t):
        return (
            t**r
            * kernel_phi(t, m)
            * mp.exp(-x * t)
            / (1 + mp.exp(t))
        )

    return mp.quad(integrand, [0, 1, 5, mp.inf])


def main():
    print("=" * 75)
    print("LEMMA 2.3 — COMPLETE MONOTONICITY VERIFICATION")
    print("=" * 75)
    print(f"Working precision: {mp.mp.dps} decimal digits")

    total_tests = 0
    minimum_value = mp.inf

    for m in M_VALUES:
        print(f"\nTesting m = {m}")
        print("-" * 75)

        for x in X_VALUES:
            print(f"\nx = {mp.nstr(x, 4)}")

            for r in R_VALUES:
                value = signed_derivative_integral(x, m, r)

                assert value > 0, (
                    f"Positivity failed: m={m}, x={x}, r={r}"
                )

                minimum_value = min(minimum_value, value)
                total_tests += 1

                print(
                    f"  r = {r:2d}: "
                    f"(-1)^r F^({r})(x) = "
                    f"{mp.nstr(value, 12)}  PASS"
                )

    print("\n" + "=" * 75)
    print(f"Total tests: {total_tests}")
    print(f"Minimum positive value: {mp.nstr(minimum_value, 15)}")
    print("COMPLETE MONOTONICITY NUMERICAL VERIFICATION: PASS")


if __name__ == "__main__":
    main()
