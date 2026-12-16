"""Graphical illustrations of Theorem 1 (Mahmoud and Agarwal, 2016)."""

from pathlib import Path
import sys

import mpmath as mp
import matplotlib.pyplot as plt
import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from formulas.nielsen_beta import nielsen_beta


PLOT_DIR = PROJECT_ROOT / "plots"
PLOT_DIR.mkdir(exist_ok=True)

mp.mp.dps = 60


def compute_data():
    """Evaluate the remainder and both bounds at logarithmic sample points."""
    x_values = np.geomspace(1e-2, 1e2, 400)

    remainder_values = []
    lower_values = []
    upper_values = []

    for x_float in x_values:
        x = mp.mpf(str(x_float))
        beta_value = nielsen_beta(x, dps=60)

        remainder = beta_value - 1 / (2 * x)
        lower = 1 / (4 * x**2 + 3)
        upper = 1 / (4 * x**2)

        remainder_values.append(float(remainder))
        lower_values.append(float(lower))
        upper_values.append(float(upper))

    return (
        x_values,
        np.array(remainder_values),
        np.array(lower_values),
        np.array(upper_values),
    )


def plot_remainder_and_bounds(data):
    """Plot the Nielsen beta remainder between its two bounds."""
    x, remainder, lower, upper = data

    fig, ax = plt.subplots(figsize=(9, 6))

    ax.loglog(x, remainder, linewidth=2.5,
              label=r"$\beta(x)-\frac{1}{2x}$")
    ax.loglog(x, lower, "--", linewidth=2,
              label=r"$\frac{1}{4x^2+3}$")
    ax.loglog(x, upper, "--", linewidth=2,
              label=r"$\frac{1}{4x^2}$")

    ax.set_xlabel(r"$x$")
    ax.set_ylabel("Value")
    ax.set_title(
        r"Theorem 1: Two-sided bounds for "
        r"$\beta(x)-\frac{1}{2x}$"
    )
    ax.grid(True, which="both", alpha=0.3)
    ax.legend()
    fig.tight_layout()

    output = PLOT_DIR / "theorem_1_beta_bounds.png"
    fig.savefig(output, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved: {output}")


def plot_bound_gaps(data):
    """Plot the positive differences separating the remainder from its bounds."""
    x, remainder, lower, upper = data

    lower_gap = remainder - lower
    upper_gap = upper - remainder

    fig, ax = plt.subplots(figsize=(9, 6))

    ax.loglog(x, lower_gap, linewidth=2.5,
              label=r"$\beta(x)-\frac{1}{2x}"
                    r"-\frac{1}{4x^2+3}$")
    ax.loglog(x, upper_gap, linewidth=2.5,
              label=r"$\frac{1}{4x^2}"
                    r"-\beta(x)+\frac{1}{2x}$")

    ax.set_xlabel(r"$x$")
    ax.set_ylabel("Positive gap")
    ax.set_title("Theorem 1: Gaps between the function and its bounds")
    ax.grid(True, which="both", alpha=0.3)
    ax.legend()
    fig.tight_layout()

    output = PLOT_DIR / "theorem_1_beta_bound_gaps.png"
    fig.savefig(output, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved: {output}")


def main():
    print("GENERATING GRAPHS FOR THEOREM 1 (2016)")
    print("=" * 65)

    data = compute_data()

    x, remainder, lower, upper = data

    print(f"Number of plotted points: {len(x)}")
    print(f"Domain displayed: [{x[0]:.2e}, {x[-1]:.2e}]")
    print("Checking positivity of both gaps...")

    lower_gap = remainder - lower
    upper_gap = upper - remainder

    print("Minimum sampled lower gap:", np.min(lower_gap))
    print("Minimum sampled upper gap:", np.min(upper_gap))

    if np.any(lower_gap <= 0) or np.any(upper_gap <= 0):
        raise ArithmeticError("A sampled point violates Theorem 1.")

    plot_remainder_and_bounds(data)
    plot_bound_gaps(data)

    print("=" * 65)
    print("Both graphical illustrations generated successfully.")


if __name__ == "__main__":
    main()
