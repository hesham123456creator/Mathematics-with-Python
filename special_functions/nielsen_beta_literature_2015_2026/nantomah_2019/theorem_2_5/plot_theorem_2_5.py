"""Plot Nantomah (2019), Theorem 2.5."""

import numpy as np
import matplotlib.pyplot as plt
from scipy.special import digamma


def beta(x):
    """Nielsen's beta function."""
    return 0.5 * (digamma((x + 1) / 2) - digamma(x / 2))


def main():
    x = np.logspace(-2, 2, 1000)

    actual = beta(x)
    common_term = 1 / x - np.exp(1 / (x + 1))

    lower = 1 + common_term
    upper = np.e - np.log(2) + common_term

    fig, ax = plt.subplots(figsize=(10, 6))

    ax.loglog(x, actual, linewidth=2.5, label=r'$\beta(x)$')
    ax.loglog(x, lower, '--', linewidth=2, label='Lower bound')
    ax.loglog(x, upper, '--', linewidth=2, label='Upper bound')

    ax.set_xlabel(r'$x$', fontsize=12)
    ax.set_ylabel('Function values', fontsize=12)
    ax.set_title("Nantomah (2019), Theorem 2.5", fontsize=14)
    ax.grid(True, which='both', linestyle=':', alpha=0.6)
    ax.legend(fontsize=11)

    fig.tight_layout()

    output = (
        "special_functions/nielsen_beta_literature_2015_2026/"
        "nantomah_2019/theorem_2_5/theorem_2_5_bounds.png"
    )
    fig.savefig(output, dpi=300, bbox_inches="tight")
    print("Graph saved to:", output)
    plt.show()


if __name__ == "__main__":
    main()
