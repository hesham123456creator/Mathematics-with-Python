import math
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


def kernel(t, h, s, r):
    """Laplace kernel for chi_{s,r}(x,h)."""
    base = 2.0 * (-np.expm1(-h * t)) / (-np.expm1(-2.0 * t))
    correction = s * t ** (r - 1) / math.factorial(r - 1)
    return base - correction


def main():
    output_dir = Path(__file__).resolve().parent / "plots"
    output_dir.mkdir(parents=True, exist_ok=True)

    t = np.linspace(1e-5, 10.0, 2000)

    fig, axes = plt.subplots(1, 2, figsize=(13, 5))

    # Case 1: r = 1, s = h = 1 (boundary case).
    k1 = kernel(t, h=1.0, s=1.0, r=1)
    axes[0].plot(t, k1, linewidth=2, label=r"$K_{1,1,1}(t)$")
    axes[0].set_title(r"Case 1: $r=1,\ h=s=1$")
    axes[0].set_xlabel(r"$t$")
    axes[0].set_ylabel(r"$K_{h,s,r}(t)$")
    axes[0].legend()
    axes[0].grid(True, alpha=0.3)

    # Case 2: r = 2, s = -1.
    k2 = kernel(t, h=1.0, s=-1.0, r=2)
    axes[1].plot(t, k2, linewidth=2, label=r"$K_{1,-1,2}(t)$")
    axes[1].set_title(r"Case 2: $r=2,\ h=1,\ s=-1$")
    axes[1].set_xlabel(r"$t$")
    axes[1].set_ylabel(r"$K_{h,s,r}(t)$")
    axes[1].legend()
    axes[1].grid(True, alpha=0.3)

    for ax in axes:
        ax.axhline(0.0, linewidth=1, linestyle="--")
        ax.set_xlim(0, 10)

    fig.suptitle("Kernel Positivity in Lemma 3.2", fontsize=14)
    fig.tight_layout()

    output_path = output_dir / "lemma_3_2_kernel_positivity.png"
    fig.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close(fig)

    print(f"Graph saved to: {output_path}")


if __name__ == "__main__":
    main()
