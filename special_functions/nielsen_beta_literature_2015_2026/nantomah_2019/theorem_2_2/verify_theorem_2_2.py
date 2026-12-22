"""
Numerical verification of Theorem 2.2
Nantomah (2019), New Inequalities for Nielsen's Beta Function.

The analytical proof is documented separately.
This script provides high-precision numerical checks and a graph.
"""

import mpmath as mp
import numpy as np
import matplotlib.pyplot as plt


mp.mp.dps = 60


def beta(t):
    """Nielsen's beta function."""
    return (mp.digamma((t + 1) / 2) - mp.digamma(t / 2)) / 2


def alpha(x, s):
    """Auxiliary function in Theorem 2.2."""
    return beta(x + 1) ** s / beta(s * x + 1)


def theorem_bounds(s):
    """Return the lower and upper bounds in Theorem 2.2."""
    lower = s * (1 - mp.log(2)) ** s / (1 - s * beta(s))
    upper = mp.log(2) ** (s - 1)
    return lower, upper


def verify():
    """Check Theorem 2.2 on a numerical grid."""
    s_values = [
        mp.mpf("1"),
        mp.mpf("1.25"),
        mp.mpf("1.5"),
        mp.mpf("2"),
        mp.mpf("3"),
        mp.mpf("5"),
        mp.mpf("10"),
    ]

    x_values = [
        mp.mpf(str(x))
        for x in np.linspace(0.001, 0.999, 1000)
    ]

    print("=" * 72)
    print("NUMERICAL VERIFICATION OF THEOREM 2.2")
    print("Nantomah (2019)")
    print("=" * 72)
    print(f"Working precision: {mp.mp.dps} decimal digits")
    print(f"Number of x-points: {len(x_values)}")
    print()

    # Check the integral-representation values at two known points.
    assert mp.almosteq(beta(1), mp.log(2))
    assert mp.almosteq(beta(2), 1 - mp.log(2))

    print("Basic beta-function checks: PASS")
    print()

    overall_pass = True

    for s in s_values:
        lower, upper = theorem_bounds(s)

        values = [alpha(x, s) for x in x_values]

        min_lower_margin = min(v - lower for v in values)
        min_upper_margin = min(upper - v for v in values)

        if s == 1:
            passed = all(
                mp.almosteq(v, 1) for v in values
            )
            print(f"s = {s}")
            print("  Equality case:")
            print(f"  Maximum |alpha(x) - 1| = "
                  f"{mp.nstr(max(abs(v - 1) for v in values), 12)}")
            print(f"  Result: {'PASS' if passed else 'FAIL'}")
        else:
            passed = (
                min_lower_margin > 0
                and min_upper_margin > 0
            )

            print(f"s = {s}")
            print(f"  Lower bound = {mp.nstr(lower, 20)}")
            print(f"  Upper bound = {mp.nstr(upper, 20)}")
            print("  Minimum lower margin = "
                  f"{mp.nstr(min_lower_margin, 12)}")
            print("  Minimum upper margin = "
                  f"{mp.nstr(min_upper_margin, 12)}")
            print(f"  Result: {'PASS' if passed else 'FAIL'}")

        print()

        if not passed:
            overall_pass = False

    print("=" * 72)
    print("OVERALL RESULT:", "PASS" if overall_pass else "FAIL")
    print("=" * 72)

    return overall_pass


def plot_auxiliary_function():
    """Plot alpha(x) and its endpoint bounds for selected s values."""
    x_values = np.linspace(0.001, 0.999, 500)

    s_values = [1.5, 2, 3]

    plt.figure(figsize=(10, 6))

    for s_float in s_values:
        s = mp.mpf(str(s_float))

        y_values = [
            float(alpha(mp.mpf(str(x)), s))
            for x in x_values
        ]

        lower, upper = theorem_bounds(s)

        plt.plot(
            x_values,
            y_values,
            label=fr"$s={s_float}$",
        )

        plt.axhline(
            float(lower),
            linestyle="--",
            alpha=0.6,
        )

        plt.axhline(
            float(upper),
            linestyle=":",
            alpha=0.6,
        )

    plt.xlabel(r"$x$")
    plt.ylabel(r"$\alpha(x)$")
    plt.title(
        "Theorem 2.2: Auxiliary Function and Endpoint Bounds"
    )
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()

    output_file = "theorem_2_2_auxiliary_function.png"
    plt.savefig(output_file, dpi=300)
    plt.show()

    print(f"Graph saved as: {output_file}")


if __name__ == "__main__":
    verification_passed = verify()

    if verification_passed:
        plot_auxiliary_function()
    else:
        raise SystemExit(
            "Numerical verification failed. Graph was not generated."
        )
