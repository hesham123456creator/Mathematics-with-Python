import numpy as np
import matplotlib.pyplot as plt
from scipy.special import digamma, gammaln


def beta(x):
    return 0.5 * (digamma((x + 1) / 2) - digamma(x / 2))


def log_gamma_ratio(x):
    return (
        gammaln(x / 2)
        + gammaln(x / 2 + 1)
        - 2 * gammaln(x / 2 + 0.5)
    )


def main():
    x = np.logspace(-4, 4, 2000)

    lower = beta(x + 1)
    middle = log_gamma_ratio(x)
    upper = beta(x)

    lower_margin = middle - lower
    upper_margin = upper - middle

    # Figure 1: Theorem 2.14 bounds
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.semilogx(x, lower, label=r'$\beta(x+1)$')
    ax.semilogx(x, middle, label='Logarithm of Gamma ratio')
    ax.semilogx(x, upper, label=r'$\beta(x)$')
    ax.set_xlabel(r'$x$')
    ax.set_ylabel('Function value')
    ax.set_title('Theorem 2.14: Logarithmic Gamma Ratio and Bounds')
    ax.grid(True, which='both', alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig('special_functions/nielsen_beta_literature_2015_2026/'
                'nantomah_2019/theorem_2_14/theorem_2_14_bounds.png',
                dpi=300)
    plt.close(fig)

    # Figure 2: Strict inequality margins
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.loglog(x, lower_margin, label='Lower margin')
    ax.loglog(x, upper_margin, label='Upper margin')
    ax.set_xlabel(r'$x$')
    ax.set_ylabel('Positive margin')
    ax.set_title('Theorem 2.14: Strict Inequality Margins')
    ax.grid(True, which='both', alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig('special_functions/nielsen_beta_literature_2015_2026/'
                'nantomah_2019/theorem_2_14/theorem_2_14_margins.png',
                dpi=300)
    plt.close(fig)

    print('Theorem 2.14 graphs generated successfully.')
    print('1. theorem_2_14_bounds.png')
    print('2. theorem_2_14_margins.png')


if __name__ == '__main__':
    main()
