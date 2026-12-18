from pathlib import Path

import mpmath as mp
import numpy as np
import matplotlib.pyplot as plt

mp.mp.dps = 50

ROOT = Path(__file__).resolve().parent
PLOT_DIR = ROOT / "plots"
PLOT_DIR.mkdir(exist_ok=True)


def bateman_g(x):
    return mp.digamma((x + 1) / 2) - mp.digamma(x / 2)


def coefficient(r):
    return (2 ** (2 * r) - 1) * mp.bernoulli(2 * r) / r


def bounds(x, m):
    lower = mp.mpf(1) / (2 * x)
    upper = mp.mpf(1) / (2 * x)

    for r in range(1, 2 * m + 1):
        lower += coefficient(r) / (2 * x ** (2 * r))

    for r in range(1, 2 * m):
        upper += coefficient(r) / (2 * x ** (2 * r))

    return lower, upper


def figure_bounds():
    x_values = np.linspace(1.0, 10.0, 300)
    exact = np.array([float(bateman_g(mp.mpf(x)) / 2) for x in x_values])

    lower_1, upper_1 = [], []
    lower_2, upper_2 = [], []

    for x in x_values:
        lo, hi = bounds(mp.mpf(x), 1)
        lower_1.append(float(lo))
        upper_1.append(float(hi))

        lo, hi = bounds(mp.mpf(x), 2)
        lower_2.append(float(lo))
        upper_2.append(float(hi))

    plt.figure(figsize=(10, 6))
    plt.plot(x_values, exact, linewidth=2.5, label=r"Exact value $G(x)/2$")
    plt.plot(x_values, lower_1, "--", label=r"Lower bound ($m=1$)")
    plt.plot(x_values, upper_1, "--", label=r"Upper bound ($m=1$)")
    plt.plot(x_values, lower_2, ":", linewidth=2, label=r"Lower bound ($m=2$)")
    plt.plot(x_values, upper_2, ":", linewidth=2, label=r"Upper bound ($m=2$)")

    plt.xlabel(r"$x$")
    plt.ylabel("Value")
    plt.title("Lemma 3.1: Exact Tail and Corrected Bounds")
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()

    output = PLOT_DIR / "lemma_3_1_corrected_bounds.png"
    plt.savefig(output, dpi=300)
    plt.close()
    print(f"Saved: {output}")


def figure_asymptotic_correction():
    x_values = np.logspace(1, 3, 250)
    scaled = []

    for x in x_values:
        xx = mp.mpf(str(x))
        value = xx**2 * (bateman_g(xx) / 2 - 1 / (2 * xx))
        scaled.append(float(value))

    plt.figure(figsize=(10, 6))
    plt.semilogx(
        x_values,
        scaled,
        linewidth=2.5,
        label=r"$x^2\left(G(x)/2-1/(2x)\right)$",
    )
    plt.axhline(
        0.25,
        linestyle="--",
        linewidth=2,
        label=r"Theoretical limit $1/4$",
    )

    plt.xlabel(r"$x$ (logarithmic scale)")
    plt.ylabel("Scaled correction")
    plt.title("Convergence to the First Bernoulli Coefficient")
    plt.grid(True, which="both", alpha=0.3)
    plt.legend()
    plt.tight_layout()

    output = PLOT_DIR / "lemma_3_1_first_bernoulli_correction.png"
    plt.savefig(output, dpi=300)
    plt.close()
    print(f"Saved: {output}")


def main():
    figure_bounds()
    figure_asymptotic_correction()
    print("Plot generation completed.")


if __name__ == "__main__":
    main()
