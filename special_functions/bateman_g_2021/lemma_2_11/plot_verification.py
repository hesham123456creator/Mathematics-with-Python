"""Plots for the strict complete monotonicity result in Lemma 2.11."""

from pathlib import Path

import numpy as np
import mpmath as mp
import matplotlib.pyplot as plt


OUTPUT_DIR = Path(__file__).resolve().parent
mp.mp.dps = 40


def kernel(t):
    return mp.tanh(t / 2) - mp.sin(t / mp.sqrt(2)) / mp.sqrt(2)


def U(x):
    return (
        mp.digamma((x + 1) / 2)
        - mp.digamma(x / 2)
        - 1 / x
        - 1 / (2 * x**2 + 1)
    )


def signed_derivative(n, x):
    return (-1)**n * mp.diff(U, x, n)


def plot_kernel():
    t_values = np.linspace(0.001, 10, 1200)
    lambda_values = np.array(
        [float(kernel(mp.mpf(str(t)))) for t in t_values]
    )

    T1 = float(mp.sqrt((4 * mp.sqrt(3399) - 120) / 17))
    T2 = float(mp.log((mp.sqrt(2) + 1) / (mp.sqrt(2) - 1)))

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(t_values, lambda_values, label=r"$\lambda(t)$")
    ax.axhline(0, linewidth=0.8)
    ax.axvline(T1, linestyle="--", label=rf"$T_1={T1:.4f}$")
    ax.axvline(T2, linestyle=":", label=rf"$T_2={T2:.4f}$")

    ax.set_xlabel(r"$t$")
    ax.set_ylabel(r"$\lambda(t)$")
    ax.set_title("Laplace kernel positivity — Lemma 2.11")
    ax.grid(True, alpha=0.3)
    ax.legend()
    fig.tight_layout()

    path = OUTPUT_DIR / "kernel_positivity.png"
    fig.savefig(path, dpi=300)
    plt.close(fig)
    print(f"Saved: {path.name}")


def plot_signed_derivatives():
    x_values = np.geomspace(0.5, 5, 100)

    fig, ax = plt.subplots(figsize=(10, 6))

    for n in range(6):
        values = [
            float(signed_derivative(n, mp.mpf(str(x))))
            for x in x_values
        ]
        ax.plot(x_values, values, label=rf"$n={n}$")

    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel(r"$x$")
    ax.set_ylabel(r"$(-1)^n U^{(n)}(x)$")
    ax.set_title("Positive signed derivatives — Lemma 2.11")
    ax.grid(True, which="both", alpha=0.3)
    ax.legend(title="Derivative order")
    fig.tight_layout()

    path = OUTPUT_DIR / "signed_derivatives.png"
    fig.savefig(path, dpi=300)
    plt.close(fig)
    print(f"Saved: {path.name}")


def plot_kernel_near_origin():
    """Magnified kernel plot near t=0 with its leading asymptotic term."""
    t_values = np.linspace(0.001, 1.0, 1000)

    lambda_values = np.array([
        float(kernel(mp.mpf(str(t)))) for t in t_values
    ])
    asymptotic_values = t_values**5 / 320

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(t_values, lambda_values, label=r"$\lambda(t)$")
    ax.plot(
        t_values,
        asymptotic_values,
        linestyle="--",
        label=r"$t^5/320$",
    )

    ax.set_xlabel(r"$t$")
    ax.set_ylabel("Kernel value")
    ax.set_title("Near-origin behavior of the Laplace kernel")
    ax.grid(True, alpha=0.3)
    ax.legend()
    fig.tight_layout()

    path = OUTPUT_DIR / "kernel_near_origin.png"
    fig.savefig(path, dpi=300)
    plt.close(fig)
    print(f"Saved: {path.name}")


if __name__ == "__main__":
    plot_kernel()
    plot_kernel_near_origin()
    plot_signed_derivatives()
    print("Both figures generated successfully.")
