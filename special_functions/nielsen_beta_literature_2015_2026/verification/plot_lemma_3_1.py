"""Graphical illustrations of Mahmoud and Agarwal (2016), Lemma 3.1.

Plots the exact absolute alternating-series remainders, their lower
and upper bounds, and the corresponding gaps.
"""

import sys
from pathlib import Path

import mpmath as mp
import numpy as np
import matplotlib.pyplot as plt

PROJECT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT / "formulas"))

from nielsen_beta import nielsen_beta


def general_bounds(a):
    lower = 1 / (2 * a) + 1 / (4 * a**2 + 3)
    upper = 1 / (2 * a) + 1 / (4 * a**2)
    return lower, upper


def calculate_cases(n_values):
    cases = {}

    # General case: representative admissible value h = 1/2.
    h = mp.mpf("0.5")
    a_general = [mp.mpf(int(n)) + h + 1 for n in n_values]
    exact_general = [nielsen_beta(a, dps=60) for a in a_general]
    bounds_general = [general_bounds(a) for a in a_general]
    cases["General case ($h=1/2$)"] = (
        [float(v) for v in exact_general],
        [float(v[0]) for v in bounds_general],
        [float(v[1]) for v in bounds_general],
    )

    # Alternating harmonic-series remainder: h = 0.
    a_harmonic = [mp.mpf(int(n)) + 1 for n in n_values]
    exact_harmonic = [nielsen_beta(a, dps=60) for a in a_harmonic]
    bounds_harmonic = [general_bounds(a) for a in a_harmonic]
    cases["Harmonic remainder ($h=0$)"] = (
        [float(v) for v in exact_harmonic],
        [float(v[0]) for v in bounds_harmonic],
        [float(v[1]) for v in bounds_harmonic],
    )

    # Odd-denominator remainder: one half of beta(n + 1/2).
    a_odd = [mp.mpf(int(n)) + mp.mpf("0.5") for n in n_values]
    exact_odd = [nielsen_beta(a, dps=60) / 2 for a in a_odd]
    bounds_odd = [
        (lo / 2, hi / 2) for lo, hi in
        [general_bounds(a) for a in a_odd]
    ]
    cases["Odd-denominator remainder ($h=-1/2$)"] = (
        [float(v) for v in exact_odd],
        [float(v[0]) for v in bounds_odd],
        [float(v[1]) for v in bounds_odd],
    )

    return cases


def plot_bounds(n_values, cases, output_path):
    fig, axes = plt.subplots(1, 3, figsize=(17, 5))

    for ax, (title, (exact, lower, upper)) in zip(axes, cases.items()):
        ax.plot(n_values, exact, "o-", markersize=3,
                label="Exact remainder")
        ax.plot(n_values, lower, "--", label="Lower bound")
        ax.plot(n_values, upper, "--", label="Upper bound")
        ax.set_title(title)
        ax.set_xlabel("$n$")
        ax.set_ylabel("Remainder")
        ax.grid(True, alpha=0.3)
        ax.legend(fontsize=8)

    fig.suptitle("Lemma 3.1: Alternating-Series Remainder Bounds",
                 fontsize=14)
    fig.tight_layout()
    fig.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close(fig)


def plot_gaps(n_values, cases, output_path):
    fig, axes = plt.subplots(1, 3, figsize=(17, 5))

    for ax, (title, (exact, lower, upper)) in zip(axes, cases.items()):
        lower_gap = np.array(exact) - np.array(lower)
        upper_gap = np.array(upper) - np.array(exact)

        ax.plot(n_values, lower_gap, "o-",
                markersize=3, label="Exact − lower bound")
        ax.plot(n_values, upper_gap, "s-",
                markersize=3, label="Upper bound − exact")
        ax.set_title(title)
        ax.set_xlabel("$n$")
        ax.set_ylabel("Positive gap")
        ax.set_yscale("log")
        ax.grid(True, alpha=0.3)
        ax.legend(fontsize=8)

    fig.suptitle("Lemma 3.1: Gaps Between the Remainder and Its Bounds",
                 fontsize=14)
    fig.tight_layout()
    fig.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close(fig)


def main():
    with mp.workdps(60):
        n_values = np.arange(0, 41)
        cases = calculate_cases(n_values)

        plot_dir = PROJECT / "plots"
        plot_dir.mkdir(parents=True, exist_ok=True)

        bounds_path = plot_dir / "lemma_3_1_remainder_bounds.png"
        gaps_path = plot_dir / "lemma_3_1_remainder_gaps.png"

        plot_bounds(n_values, cases, bounds_path)
        plot_gaps(n_values, cases, gaps_path)

        print("=" * 65)
        print("LEMMA 3.1: GRAPHICAL ILLUSTRATIONS")
        print("=" * 65)
        print(f"Bounds plot: {bounds_path}")
        print(f"Gaps plot:   {gaps_path}")
        print("Cases plotted: h = 1/2, h = 0, h = -1/2")
        print("Range: n = 0, 1, ..., 40")
        print("Precision: 60 decimal digits")
        print("=" * 65)


if __name__ == "__main__":
    main()
