"""Plot Nantomah (2019), Corollary 2.4."""

import numpy as np
import matplotlib.pyplot as plt
from scipy.special import digamma


def beta(x):
    """Nielsen's beta function."""
    return 0.5 * (digamma((x + 1) / 2) - digamma(x / 2))


def main():
    x = np.logspace(-2, 2, 1000)

    actual = beta(x)
    lower = 1 / (4 * (x + 1) ** 2) + 1 / (2 * x)
    upper = 1 / (2 * x) + 1 / (2 * x ** 2)

    fig, ax = plt.subplots(figsize=(10, 6))

    ax.loglog(x, actual, linewidth=2.5, label=r'$\beta(x)$')
    ax.loglog(x, lower, '--', linewidth=2, label='Lower bound')
    ax.loglog(x, upper, '--', linewidth=2, label='Upper bound')

    ax.set_xlabel(r'$x$', fontsize=12)
    ax.set_ylabel('Function values', fontsize=12)
    ax.set_title("Nantomah (2019), Corollary 2.4", fontsize=14)
    ax.grid(True, which='both', linestyle=':', alpha=0.6)
    ax.legend(fontsize=11)
    fig.tight_layout()

    output = (
        "special_functions/nielsen_beta_literature_2015_2026/"
        "nantomah_2019/corollary_2_4/corollary_2_4_bounds.png"
    )
    fig.savefig(output, dpi=300, bbox_inches="tight")
    print("Graph saved to:", output)
    plt.show()


if __name__ == "__main__":
    main()
