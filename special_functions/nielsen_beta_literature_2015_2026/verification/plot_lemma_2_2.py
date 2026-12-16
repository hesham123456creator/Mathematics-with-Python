"""Graphical illustrations for Lemma 2.2: strict complete monotonicity."""

from pathlib import Path

import mpmath as mp
import matplotlib.pyplot as plt
import numpy as np


BASE = Path(__file__).resolve().parents[1]
PLOT_DIR = BASE / "plots"
PLOT_DIR.mkdir(exist_ok=True)

mp.mp.dps = 60


def beta(x):
    return (
        mp.digamma((x + 1) / 2)
        - mp.digamma(x / 2)
    ) / 2


def f_a(x, a):
    return beta(x) - a / (2 * x)


def f_ar(x, a, r):
    return beta(x) - a / (2 * x**r)


def signed_derivative(function, x, n):
    """Compute (-1)^n times the nth derivative."""
    return (-1)**n * mp.diff(function, x, n)


def plot_function_profiles():
    x_values = np.geomspace(0.1, 10, 180)

    fig, axes = plt.subplots(1, 2, figsize=(13, 5))

    # First assertion: a <= 1
    for a in [1, 0.5, -1]:
        values = [
            float(f_a(mp.mpf(str(x)), mp.mpf(a)))
            for x in x_values
        ]
        axes[0].plot(x_values, values, linewidth=2,
                     label=rf"$a={a}$")

    axes[0].set_title(
        r"$f_a(x)=\beta(x)-\frac{a}{2x}$"
    )
    axes[0].set_xlabel(r"$x$")
    axes[0].set_ylabel(r"$f_a(x)$")
    axes[0].legend()
    axes[0].grid(True, alpha=0.3)
    axes[0].set_xscale("log")

    # Second assertion: a < 0, r >= 2
    a = mp.mpf("-1")
    for r in [2, 3, 4]:
        values = [
            float(f_ar(mp.mpf(str(x)), a, r))
            for x in x_values
        ]
        axes[1].plot(x_values, values, linewidth=2,
                     label=rf"$r={r},\ a=-1$")

    axes[1].set_title(
        r"$f_{a,r}(x)=\beta(x)-\frac{a}{2x^r}$"
    )
    axes[1].set_xlabel(r"$x$")
    axes[1].set_ylabel(r"$f_{a,r}(x)$")
    axes[1].legend()
    axes[1].grid(True, alpha=0.3)
    axes[1].set_xscale("log")

    fig.suptitle(
        "Lemma 2.2: Function Profiles for Admissible Parameters",
        fontsize=13
    )
    fig.tight_layout()

    output = PLOT_DIR / "lemma_2_2_function_profiles.png"
    fig.savefig(output, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved: {output}")


def plot_signed_derivatives():
    x_values = np.geomspace(0.2, 5, 100)

    fig, axes = plt.subplots(1, 2, figsize=(13, 5))

    # First assertion: boundary case a = 1
    for n in range(5):
        values = [
            float(signed_derivative(
                lambda t: f_a(t, mp.mpf(1)),
                mp.mpf(str(x)), n
            ))
            for x in x_values
        ]
        axes[0].semilogy(
            x_values, values, linewidth=2,
            label=rf"$n={n}$"
        )

    axes[0].set_title(
        r"$(-1)^n f_1^{(n)}(x)$, where "
        r"$f_1(x)=\beta(x)-\frac{1}{2x}$"
    )
    axes[0].set_xlabel(r"$x$")
    axes[0].set_ylabel("Signed derivative")
    axes[0].legend()
    axes[0].grid(True, which="both", alpha=0.3)

    # Second assertion: representative case a = -1, r = 2
    for n in range(5):
        values = [
            float(signed_derivative(
                lambda t: f_ar(t, mp.mpf(-1), 2),
                mp.mpf(str(x)), n
            ))
            for x in x_values
        ]
        axes[1].semilogy(
            x_values, values, linewidth=2,
            label=rf"$n={n}$"
        )

    axes[1].set_title(
        r"$(-1)^n f_{-1,2}^{(n)}(x)$, where "
        r"$f_{-1,2}(x)=\beta(x)+\frac{1}{2x^2}$"
    )
    axes[1].set_xlabel(r"$x$")
    axes[1].set_ylabel("Signed derivative")
    axes[1].legend()
    axes[1].grid(True, which="both", alpha=0.3)

    fig.suptitle(
        "Lemma 2.2: Alternating Derivative Signs",
        fontsize=13
    )
    fig.tight_layout()

    output = PLOT_DIR / "lemma_2_2_signed_derivatives.png"
    fig.savefig(output, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved: {output}")


def main():
    print("GENERATING GRAPHS FOR LEMMA 2.2")
    print("=" * 60)

    plot_function_profiles()
    plot_signed_derivatives()

    print("=" * 60)
    print("Both graphical illustrations generated.")


if __name__ == "__main__":
    main()
