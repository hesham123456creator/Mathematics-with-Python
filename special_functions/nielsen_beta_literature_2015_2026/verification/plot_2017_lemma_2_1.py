import numpy as np
import matplotlib.pyplot as plt
from scipy.special import digamma


def beta(x):
    return 0.5 * (
        digamma((x + 1) / 2) - digamma(x / 2)
    )


def lower_bound(x):
    return (
        0.5 * np.log1p(1 / (x + 2))
        + 1 / (x * (x + 1))
    )


def upper_bound(x):
    return (
        0.5 * np.log1p(1 / (x + 1))
        + 1 / (x * (x + 1))
    )


def main():
    x = np.linspace(0.1, 20, 2000)

    b = beta(x)
    lower = lower_bound(x)
    upper = upper_bound(x)

    delta_lower = b - lower
    delta_upper = upper - b

    # Figure 1: beta function and its bounds
    plt.figure(figsize=(10, 6))
    plt.plot(x, b, label=r'$\beta(x)$', linewidth=2.5)
    plt.plot(x, lower, '--', label=r'$L(x)$', linewidth=2)
    plt.plot(x, upper, '--', label=r'$U(x)$', linewidth=2)
    plt.fill_between(
        x, lower, upper, alpha=0.15,
        label='Bounding region'
    )
    plt.xlabel(r'$x$')
    plt.ylabel(r'Function values')
    plt.title("2017 Lemma 2.1: Nielsen Beta Bounds")
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(
        "special_functions/nielsen_beta_literature_2015_2026/plots/"
        "2017_lemma_2_1_bounds.png",
        dpi=300
    )
    plt.close()

    # Figure 2: positive gaps
    plt.figure(figsize=(10, 6))
    plt.semilogy(
        x, delta_lower,
        label=r'$\Delta_L(x)=\beta(x)-L(x)$',
        linewidth=2
    )
    plt.semilogy(
        x, delta_upper,
        label=r'$\Delta_U(x)=U(x)-\beta(x)$',
        linewidth=2
    )
    plt.xlabel(r'$x$')
    plt.ylabel('Positive gap (log scale)')
    plt.title("2017 Lemma 2.1: Strict Positivity of the Gaps")
    plt.grid(True, which='both', alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(
        "special_functions/nielsen_beta_literature_2015_2026/plots/"
        "2017_lemma_2_1_gaps.png",
        dpi=300
    )
    plt.close()

    print("PASS: Both graphical files were generated.")
    print("2017_lemma_2_1_bounds.png")
    print("2017_lemma_2_1_gaps.png")


if __name__ == "__main__":
    main()
