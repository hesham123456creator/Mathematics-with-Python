"""Generate graphical illustrations for Lemma 2.1."""

from pathlib import Path

import mpmath as mp
import matplotlib.pyplot as plt
import numpy as np
from sympy import bernoulli, Rational


BASE = Path(__file__).resolve().parents[1]
PLOT_DIR = BASE / "plots"
PLOT_DIR.mkdir(exist_ok=True)

mp.mp.dps = 60


def coefficient(k):
    """Exact Bernoulli coefficient c_k."""
    return Rational(2**(2 * k) - 1) * bernoulli(2 * k) / (2 * k)


def beta_exact(x):
    """Evaluate Nielsen's beta function."""
    return (
        mp.digamma((x + 1) / 2)
        - mp.digamma(x / 2)
    ) / 2


def asymptotic_sum(x, n):
    """Evaluate the N-term asymptotic approximation."""
    result = mp.mpf(1) / (2 * x)

    for k in range(1, n + 1):
        ck = mp.mpf(str(coefficient(k)))
        result += ck / x ** (2 * k)

    return result


def generate_approximation_plot():
    x_values = np.linspace(5, 50, 300)

    exact = [
        float(beta_exact(mp.mpf(str(x))))
        for x in x_values
    ]

    plt.figure(figsize=(10, 6))
    plt.plot(
        x_values, exact,
        linewidth=2.8, label=r"Exact $\beta(x)$"
    )

    for n in [1, 2, 3, 5]:
        approximation = [
            float(asymptotic_sum(mp.mpf(str(x)), n))
            for x in x_values
        ]
        plt.plot(
            x_values,
            approximation,
            linewidth=1.7,
            linestyle="--",
            label=rf"$S_{n}(x)$"
        )

    plt.xlabel(r"$x$", fontsize=12)
    plt.ylabel(r"Function value", fontsize=12)
    plt.title(
        r"Lemma 2.1: Nielsen's Beta Function and "
        r"Asymptotic Approximations"
    )
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()

    output = PLOT_DIR / "lemma_2_1_asymptotic_approximation.png"
    plt.savefig(output, dpi=300, bbox_inches="tight")
    plt.close()
    print(f"Saved: {output}")


def generate_error_plot():
    x_values = np.geomspace(5, 100, 250)

    plt.figure(figsize=(10, 6))

    for n in range(1, 6):
        errors = []

        for x in x_values:
            xx = mp.mpf(str(x))
            error = abs(beta_exact(xx) - asymptotic_sum(xx, n))
            errors.append(float(error))

        plt.semilogy(
            x_values,
            errors,
            linewidth=2,
            label=rf"$E_{n}(x)$"
        )

    plt.xlabel(r"$x$", fontsize=12)
    plt.ylabel(r"Absolute error", fontsize=12)
    plt.title(
        r"Lemma 2.1: Absolute Errors of Asymptotic Approximations"
    )
    plt.grid(True, which="both", alpha=0.3)
    plt.legend()
    plt.tight_layout()

    output = PLOT_DIR / "lemma_2_1_asymptotic_errors.png"
    plt.savefig(output, dpi=300, bbox_inches="tight")
    plt.close()
    print(f"Saved: {output}")


def main():
    print("GENERATING GRAPHS FOR LEMMA 2.1")
    print("=" * 55)

    generate_approximation_plot()
    generate_error_plot()

    print("=" * 55)
    print("Both graphical illustrations generated successfully.")


if __name__ == "__main__":
    main()
