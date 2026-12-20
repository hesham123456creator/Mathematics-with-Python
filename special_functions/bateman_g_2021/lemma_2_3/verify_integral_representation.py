"""High-precision verification of the integral representation in Lemma 2.3."""

from pathlib import Path

import mpmath as mp


OUTPUT_DIR = Path(__file__).resolve().parent
mp.mp.dps = 80

X_VALUES = [
    mp.mpf("0.5"),
    mp.mpf("1.0"),
    mp.mpf("2.0"),
    mp.mpf("5.0"),
    mp.mpf("10.0"),
]

M_VALUES = [1, 2, 3]


def kernel_phi(t, m):
    """Kernel phi_m(t) from equation (26)."""

    polynomial = mp.mpf("0")

    for k in range(1, 2 * m + 1):
        coefficient = (
            2 * (mp.power(2, 2 * k) - 1)
            * mp.bernoulli(2 * k)
            / mp.factorial(2 * k)
        )
        polynomial += coefficient * t ** (2 * k - 1)

    return mp.exp(t) - 1 - (1 + mp.exp(t)) * polynomial


def bateman_g(x):
    """Evaluate G(x) using its integral representation."""

    integrand = lambda t: (
        mp.exp(-x * t) * (1 + mp.tanh(t / 2))
    )

    return mp.quad(integrand, [0, 1, 5, mp.inf])


def original_remainder(x, m):
    """Evaluate F(x) from the original expression."""

    value = bateman_g(x) - 1 / x

    for k in range(1, 2 * m + 1):
        coefficient = (
            (mp.power(2, 2 * k) - 1)
            * mp.bernoulli(2 * k)
            / k
        )
        value -= coefficient / x ** (2 * k)

    return value


def integral_remainder(x, m):
    """Evaluate the integral representation of F(x)."""

    integrand = lambda t: (
        kernel_phi(t, m)
        * mp.exp(-x * t)
        / (1 + mp.exp(t))
    )

    return mp.quad(integrand, [0, 1, 5, mp.inf])


def main():
    print("=" * 75)
    print("LEMMA 2.3 — INTEGRAL REPRESENTATION VERIFICATION")
    print("=" * 75)
    print(f"Working precision: {mp.mp.dps} decimal digits")

    tolerance = mp.mpf("1e-50")
    maximum_error = mp.mpf("0")
    tests = 0

    for m in M_VALUES:
        print(f"\nTesting m = {m}")
        print("-" * 75)

        for x in X_VALUES:
            original = original_remainder(x, m)
            integral = integral_remainder(x, m)

            error = abs(original - integral)
            maximum_error = max(maximum_error, error)
            tests += 1

            print(f"x = {mp.nstr(x, 4)}")
            print(f"  Original expression = {mp.nstr(original, 30)}")
            print(f"  Integral expression = {mp.nstr(integral, 30)}")
            print(f"  Absolute difference = {mp.nstr(error, 8)}")

            assert error < tolerance, (
                f"Identity verification failed for m={m}, x={x}"
            )

    print("\n" + "=" * 75)
    print(f"Number of tests: {tests}")
    print(f"Maximum absolute difference: {mp.nstr(maximum_error, 12)}")
    print(f"Required tolerance: {mp.nstr(tolerance, 5)}")
    print("INTEGRAL REPRESENTATION VERIFICATION: PASS")


if __name__ == "__main__":
    main()
