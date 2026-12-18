import numpy as np
import matplotlib.pyplot as plt
from scipy.special import digamma


def G(h, x):
    return digamma((x + h) / 2) - digamma(x / 2)


def rho(h, t):
    return (
        2 * (np.exp(2*t) - np.exp((2-h)*t))
        - h * (np.exp(2*t) - 1)
        - h * (2-h) * (np.exp(2*t) - 1) * t / 2
    )


def main():
    h_values = [1.0, 1.25, 1.5, 1.75]
    x = np.logspace(-2, 2, 600)
    t = np.linspace(0.001, 3, 500)

    fig, axes = plt.subplots(1, 2, figsize=(14, 5))

    for h in h_values:
        gx = G(h, x)
        bound = h / x + h * (2-h) / (2*x**2)

        axes[0].plot(x, gx, label=fr"$G_h(x), h={h}$")
        axes[0].plot(x, bound, "--", label=fr"Bound, h={h}")

        axes[1].plot(t, rho(h, t), label=fr"$h={h}$")

    axes[0].set_xscale("log")
    axes[0].set_yscale("log")
    axes[0].set_title("Theorem 1: Function and Upper Bound")
    axes[0].set_xlabel("x")
    axes[0].set_ylabel("Value")
    axes[0].grid(True, which="both", alpha=0.3)
    axes[0].legend(fontsize=8)

    axes[1].set_title(r"Kernel $\rho_h(t)$")
    axes[1].set_xlabel("t")
    axes[1].set_ylabel(r"$\rho_h(t)$")
    axes[1].axhline(0, linestyle="--", linewidth=1)
    axes[1].grid(True, alpha=0.3)
    axes[1].legend()

    fig.tight_layout()

    output = (
        "special_functions/bateman_g_2018/"
        "theorem_1/plots/theorem_1_verification.png"
    )
    fig.savefig(output, dpi=300, bbox_inches="tight")
    print("Plot saved to:", output)


if __name__ == "__main__":
    main()
