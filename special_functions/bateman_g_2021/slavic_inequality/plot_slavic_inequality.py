
"""
Plot Slavic's inequality for the gamma ratio.

R(x) = Gamma(x + 1/2) / Gamma(x + 1)

The script generates:
1. Gamma ratio and Slavic lower/upper bounds.
2. Absolute errors.
3. Relative errors.

All computations use mpmath for numerical evaluation.
"""

from pathlib import Path

import mpmath as mp
import numpy as np
import matplotlib.pyplot as plt


mp.mp.dps = 50

OUTPUT_DIR = Path(__file__).resolve().parent / "plots"
OUTPUT_DIR.mkdir(exist_ok=True)

# Plotting interval
X_MIN = 0.5
X_MAX = 20.0
NUMBER_OF_POINTS = 500

# Truncation orders
ORDERS = [1, 2, 3]


def gamma_ratio(x):
    """Return Gamma(x+1/2)/Gamma(x+1)."""
    return mp.gamma(x + mp.mpf("0.5")) / mp.gamma(x + 1)


def coefficient(k):
    """Return c_k = (1-2^(-2k))*B_(2k)/k."""
    return (
        (1 - mp.power(2, -2 * k))
        * mp.bernoulli(2 * k)
        / k
    )


def slavic_lower_bound(x, l):
    """Lower bound, with sum from k=1 to 2l-1."""
    exponent = mp.fsum(
        coefficient(k) / ((1 - 2 * k) * x ** (2 * k - 1))
        for k in range(1, 2 * l)
    )
    return mp.exp(exponent) / mp.sqrt(x)


def slavic_upper_bound(x, m):
    """Upper bound, with sum from k=1 to 2m."""
    exponent = mp.fsum(
        coefficient(k) / ((1 - 2 * k) * x ** (2 * k - 1))
        for k in range(1, 2 * m + 1)
    )
    return mp.exp(exponent) / mp.sqrt(x)


def main():
    x_values = np.linspace(X_MIN, X_MAX, NUMBER_OF_POINTS)

    ratio_values = []
    for x in x_values:
        ratio_values.append(float(gamma_ratio(mp.mpf(str(x)))))

    ratio_values = np.array(ratio_values)

    # --------------------------------------------------
    # Figure 1: Gamma ratio and Slavic bounds
    # --------------------------------------------------
    fig, ax = plt.subplots(figsize=(10, 6))

    ax.plot(
        x_values,
        ratio_values,
        label=r"$\Gamma(x+1/2)/\Gamma(x+1)$",
        linewidth=2.5,
    )

    for order in ORDERS:
        lower_values = np.array([
            float(slavic_lower_bound(mp.mpf(str(x)), order))
            for x in x_values
        ])

        upper_values = np.array([
            float(slavic_upper_bound(mp.mpf(str(x)), order))
            for x in x_values
        ])

        ax.plot(
            x_values,
            lower_values,
            linestyle="--",
            linewidth=1.5,
            label=fr"Lower bound, $l={order}$",
        )

        ax.plot(
            x_values,
            upper_values,
            linestyle=":",
            linewidth=1.5,
            label=fr"Upper bound, $m={order}$",
        )

    ax.set_xlabel(r"$x$", fontsize=12)
    ax.set_ylabel("Function value", fontsize=12)
    ax.set_title("Slavic's inequality: Gamma ratio and bounds")
    ax.grid(True, alpha=0.3)
    ax.legend(fontsize=9)
    fig.tight_layout()

    fig.savefig(
        OUTPUT_DIR / "slavic_bounds_comparison.png",
        dpi=300,
    )
    plt.close(fig)

    # --------------------------------------------------
    # Figure 2: Absolute errors
    # --------------------------------------------------
    fig, ax = plt.subplots(figsize=(10, 6))

    for order in ORDERS:
        lower_errors = []
        upper_errors = []

        for x in x_values:
            xx = mp.mpf(str(x))
            exact = gamma_ratio(xx)

            lower = slavic_lower_bound(xx, order)
            upper = slavic_upper_bound(xx, order)

            lower_errors.append(float(exact - lower))
            upper_errors.append(float(upper - exact))

        ax.plot(
            x_values,
            lower_errors,
            linewidth=1.8,
            label=fr"Lower error, $l={order}$",
        )

        ax.plot(
            x_values,
            upper_errors,
            linestyle="--",
            linewidth=1.8,
            label=fr"Upper error, $m={order}$",
        )

    ax.set_xlabel(r"$x$", fontsize=12)
    ax.set_ylabel("Absolute error", fontsize=12)
    ax.set_title("Absolute errors of Slavic's bounds")
    ax.grid(True, alpha=0.3)
    ax.legend(fontsize=9)
    fig.tight_layout()

    fig.savefig(
        OUTPUT_DIR / "slavic_absolute_errors.png",
        dpi=300,
    )
    plt.close(fig)

    # --------------------------------------------------
    # Figure 3: Relative errors
    # --------------------------------------------------
    fig, ax = plt.subplots(figsize=(10, 6))

    for order in ORDERS:
        lower_relative_errors = []
        upper_relative_errors = []

        for x in x_values:
            xx = mp.mpf(str(x))
            exact = gamma_ratio(xx)

            lower = slavic_lower_bound(xx, order)
            upper = slavic_upper_bound(xx, order)

            lower_relative_errors.append(
                float((exact - lower) / exact)
            )
            upper_relative_errors.append(
                float((upper - exact) / exact)
            )

        ax.semilogy(
            x_values,
            lower_relative_errors,
            linewidth=1.8,
            label=fr"Lower relative error, $l={order}$",
        )

        ax.semilogy(
            x_values,
            upper_relative_errors,
            linestyle="--",
            linewidth=1.8,
            label=fr"Upper relative error, $m={order}$",
        )

    ax.set_xlabel(r"$x$", fontsize=12)
    ax.set_ylabel("Relative error", fontsize=12)
    ax.set_title("Relative errors of Slavic's bounds")
    ax.grid(True, which="both", alpha=0.3)
    ax.legend(fontsize=9)
    fig.tight_layout()

    fig.savefig(
        OUTPUT_DIR / "slavic_relative_errors.png",
        dpi=300,
    )
    plt.close(fig)

    print("Slavic inequality plotting completed.")
    print(f"Figures saved in: {OUTPUT_DIR}")
    print("1. slavic_bounds_comparison.png")
    print("2. slavic_absolute_errors.png")
    print("3. slavic_relative_errors.png")


if __name__ == "__main__":
    main()
