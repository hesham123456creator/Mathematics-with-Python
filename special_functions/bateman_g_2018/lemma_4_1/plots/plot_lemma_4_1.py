import numpy as np
import matplotlib.pyplot as plt
from scipy.special import digamma


def G(h, x):
    return digamma((x + h) / 2) - digamma(x / 2)


def main():
    x = np.logspace(-2, 2, 600)
    h_values = [0.5, 1.0, 1.5]

    fig, axes = plt.subplots(1, 3, figsize=(17, 5))

    for ax, h in zip(axes, h_values):
        gx = G(h, x)
        published = 2 / x + h * (2 - h) / (2 * x**2)
        stronger = 2 / x

        ax.plot(x, gx, label=r"$G_h(x)$", linewidth=2)
        ax.plot(
            x, published, "--",
            label="Published upper bound", linewidth=1.8
        )
        ax.plot(
            x, stronger, ":",
            label=r"Stronger bound $2/x$", linewidth=2
        )

        ax.set_xscale("log")
        ax.set_yscale("log")
        ax.set_title(f"h = {h}")
        ax.set_xlabel("x")
        ax.set_ylabel("Value")
        ax.grid(True, which="both", alpha=0.3)
        ax.legend()

    fig.suptitle("Lemma 4.1: Published and Stronger Upper Bounds")
    fig.tight_layout()

    output = (
        "special_functions/bateman_g_2018/"
        "lemma_4_1/plots/lemma_4_1_bounds.png"
    )
    fig.savefig(output, dpi=300, bbox_inches="tight")
    print(f"Plot saved to: {output}")


if __name__ == "__main__":
    main()
