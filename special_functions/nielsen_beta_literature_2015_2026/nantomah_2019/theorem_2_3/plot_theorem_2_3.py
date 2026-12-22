"""Plot the two bounds in Nantomah (2019), Theorem 2.3."""

import numpy as np
import matplotlib.pyplot as plt
from scipy.special import digamma


def beta(x):
    return 0.5 * (digamma((x + 1) / 2) - digamma(x / 2))


def main():
    x = np.logspace(-2, 2, 500)
    r = 0.0
    s = 1.0

    actual = beta(x + r) - beta(x + s)
    lower = (s - r) / (2 * (x + s) ** 2)
    upper = (s - r) / (x + r) ** 2

    plt.figure(figsize=(9, 6))
    plt.loglog(x, actual, label=r'$\beta(x+r)-\beta(x+s)$')
    plt.loglog(x, lower, '--', label='Lower bound')
    plt.loglog(x, upper, '--', label='Upper bound')

    plt.xlabel(r'$x$')
    plt.ylabel('Value')
    plt.title(
        r'Nantomah (2019), Theorem 2.3: $r=0,\ s=1$'
    )
    plt.grid(True, which='both', alpha=0.3)
    plt.legend()
    plt.tight_layout()

    output = (
        'special_functions/nielsen_beta_literature_2015_2026/'
        'nantomah_2019/theorem_2_3/theorem_2_3_bounds.png'
    )
    plt.savefig(output, dpi=300, bbox_inches='tight')
    print("Graph saved to:", output)
    plt.show()


if __name__ == "__main__":
    main()
