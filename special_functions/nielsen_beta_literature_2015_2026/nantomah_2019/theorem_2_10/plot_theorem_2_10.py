"""
Plotting the bounds in Nantomah (2019), Theorem 2.10.

Compares inequalities (15) and (16) for the Nielsen beta function.
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.special import digamma, polygamma


def beta_function(x):
    """Nielsen beta function."""
    return 0.5 * (
        digamma((x + 1) / 2)
        - digamma(x / 2)
    )


def trigamma(x):
    """Trigamma function."""
    return polygamma(1, x)


def main():
    x = np.logspace(-2, 2, 1200)

    beta = beta_function(x)

    # Bounds from inequality (15).
    lower_15 = 0.25 * trigamma((x + 1) / 2)
    upper_15 = 0.25 * trigamma(x / 2)

    # Bounds from inequality (16).
    lower_16 = 0.25 * trigamma(x / 2 + 0.25)
    upper_16 = 0.125 * (
        trigamma(x / 2)
        + trigamma(x / 2 + 0.5)
    )

    fig, ax = plt.subplots(figsize=(11, 7))

    ax.loglog(
        x, beta,
        linewidth=2.8,
        label=r"$\beta(x)$",
    )

    ax.loglog(
        x, lower_15,
        linestyle="--",
        linewidth=1.8,
        label=r"Lower bound (15)",
    )

    ax.loglog(
        x, upper_15,
        linestyle="--",
        linewidth=1.8,
        label=r"Upper bound (15)",
    )

    ax.loglog(
        x, lower_16,
        linestyle="-.",
        linewidth=2,
        label=r"Sharper lower bound (16)",
    )

    ax.loglog(
        x, upper_16,
        linestyle="-.",
        linewidth=2,
        label=r"Sharper upper bound (16)",
    )

    ax.set_xlabel(r"$x$", fontsize=13)
    ax.set_ylabel("Function and bounds", fontsize=13)

    ax.set_title(
        "Nielsen Beta Function: Theorem 2.10",
        fontsize=15,
    )

    ax.grid(True, which="both", linestyle=":", alpha=0.7)
    ax.legend(fontsize=10)
    fig.tight_layout()

    output_file = (
        "special_functions/nielsen_beta_literature_2015_2026/"
        "nantomah_2019/theorem_2_10/theorem_2_10_bounds.png"
    )

    fig.savefig(output_file, dpi=300, bbox_inches="tight")
    print(f"Graph saved successfully: {output_file}")

    plt.show()


if __name__ == "__main__":
    main()
