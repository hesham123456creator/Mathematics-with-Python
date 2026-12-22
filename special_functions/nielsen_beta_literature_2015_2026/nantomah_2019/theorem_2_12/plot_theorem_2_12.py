"""
Plots for Nantomah (2019), Theorem 2.12.

Figure 1: Gamma ratio and its two bounds.
Figure 2: Positive lower and upper margins.
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.special import digamma, gammaln


def beta_function(x):
    """Nielsen beta function."""
    return 0.5 * (
        digamma((x + 1) / 2)
        - digamma(x / 2)
    )


def log_gamma_ratio(x):
    """Logarithm of the Gamma-function ratio."""
    return (
        gammaln(x / 2)
        + gammaln(x / 2 + 1)
        - 2 * gammaln(x / 2 + 0.5)
    )


def main():
    x = np.logspace(-2, 2, 1200)

    log_ratio = log_gamma_ratio(x)
    log_lower = beta_function(x + 0.5)
    log_upper = 1 / (2 * x)

    # Figure 1: compare logarithms to avoid overflow and
    # make the ordering of the bounds easier to inspect.
    fig, ax = plt.subplots(figsize=(11, 7))

    ax.loglog(
        x, log_ratio,
        linewidth=2.8,
        label=r"$\log R(x)$",
    )
    ax.loglog(
        x, log_lower,
        linestyle="--",
        linewidth=2,
        label=r"Lower bound: $\beta(x+1/2)$",
    )
    ax.loglog(
        x, log_upper,
        linestyle="-.",
        linewidth=2,
        label=r"Upper bound: $1/(2x)$",
    )

    ax.set_xlabel(r"$x$", fontsize=13)
    ax.set_ylabel("Logarithmic quantities", fontsize=13)
    ax.set_title(
        "Nantomah (2019), Theorem 2.12: Gamma Ratio Bounds",
        fontsize=14,
    )
    ax.grid(True, which="both", linestyle=":", alpha=0.7)
    ax.legend(fontsize=10)
    fig.tight_layout()

    fig.savefig(
        "special_functions/nielsen_beta_literature_2015_2026/"
        "nantomah_2019/theorem_2_12/theorem_2_12_bounds.png",
        dpi=300,
        bbox_inches="tight",
    )

    # Figure 2: the strict margins.
    lower_margin = log_ratio - log_lower
    upper_margin = log_upper - log_ratio

    fig2, ax2 = plt.subplots(figsize=(11, 7))

    ax2.loglog(
        x, lower_margin,
        linewidth=2.5,
        label=r"$\log R(x)-\beta(x+1/2)$",
    )
    ax2.loglog(
        x, upper_margin,
        linewidth=2.5,
        label=r"$1/(2x)-\log R(x)$",
    )

    ax2.set_xlabel(r"$x$", fontsize=13)
    ax2.set_ylabel("Positive margins", fontsize=13)
    ax2.set_title(
        "Theorem 2.12: Strict Inequality Margins",
        fontsize=14,
    )
    ax2.grid(True, which="both", linestyle=":", alpha=0.7)
    ax2.legend(fontsize=10)
    fig2.tight_layout()

    fig2.savefig(
        "special_functions/nielsen_beta_literature_2015_2026/"
        "nantomah_2019/theorem_2_12/theorem_2_12_margins.png",
        dpi=300,
        bbox_inches="tight",
    )

    print("Both graphs saved successfully.")
    plt.show()


if __name__ == "__main__":
    main()
