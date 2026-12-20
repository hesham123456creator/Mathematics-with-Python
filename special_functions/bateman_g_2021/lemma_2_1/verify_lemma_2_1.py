"""Exact SymPy verification and plots for Lemma 2.1 (2021 paper).

Run: python verify_lemma_2_1.py
Requires: sympy, numpy, matplotlib
"""
from pathlib import Path
import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parent


def rhs_12(s: int):
    total = sum(
        2 * (2**(2*k) - 1) * sp.binomial(2*s + 1, 2*k) * sp.bernoulli(2*k)
        for k in range(1, s)
    )
    return sp.simplify(
        (1 - sp.Rational(total, 2*s + 1)) / (2 * (2**(2*s) - 1))
    )


def rhs_13(s: int):
    total = sum(
        (2**(2*k) - 1) * sp.binomial(2*s, 2*k) * sp.bernoulli(2*k)
        for k in range(1, s)
    )
    return sp.simplify((s - total) / (2 * (2**(2*s) - 1)))


def main():
    S = list(range(1, 21))
    bernoulli = [sp.bernoulli(2*s) for s in S]
    values12 = [rhs_12(s) for s in S]
    values13 = [rhs_13(s) for s in S]
    residual12 = [sp.simplify(a-b) for a, b in zip(bernoulli, values12)]
    residual13 = [sp.simplify(a-b) for a, b in zip(bernoulli, values13)]

    assert all(r == 0 for r in residual12)
    assert all(r == 0 for r in residual13)
    print("EXACT VERIFICATION: PASS for s = 1,...,20")
    print("Maximum exact residual, identity (12):", max(map(abs, residual12)))
    print("Maximum exact residual, identity (13):", max(map(abs, residual13)))
    print("All values were computed with exact SymPy rational arithmetic.")

    # Plot 1: growth of |B_(2s)|, with sign shown by marker style.
    magnitudes = [float(sp.log(abs(v), 10)) for v in bernoulli]
    signs = ["positive" if v > 0 else "negative" for v in bernoulli]
    fig, ax = plt.subplots(figsize=(8, 5))
    for sign, marker in [("positive", "o"), ("negative", "s")]:
        idx = [i for i, item in enumerate(signs) if item == sign]
        ax.plot([S[i] for i in idx], [magnitudes[i] for i in idx],
                marker=marker, linestyle="-", label=f"B_(2s) {sign}")
    ax.set_xlabel("s")
    ax.set_ylabel(r"$\log_{10}|B_{2s}|$")
    ax.set_title(r"Growth of the even Bernoulli numbers $B_{2s}$")
    ax.grid(True, alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig(OUT / "bernoulli_growth.png", dpi=180)
    plt.close(fig)

    # Plot 2: exact residuals are all zero; use a linear axis to show that fact.
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(S, [0.0] * len(S), "o", label="Identity (12)")
    ax.plot(S, [0.0] * len(S), "x", markersize=9, label="Identity (13)")
    ax.set_xlabel("s")
    ax.set_ylabel("Exact absolute residual")
    ax.set_title("Exact verification residuals for Lemma 2.1")
    ax.set_ylim(-1e-12, 1e-12)
    ax.grid(True, alpha=0.3)
    ax.legend()
    ax.text(0.5, 0.08, "Both residuals are exactly zero for every tested s",
            transform=ax.transAxes, ha="center")
    fig.tight_layout()
    fig.savefig(OUT / "lemma_2_1_exact_residuals.png", dpi=180)
    plt.close(fig)
    print("Plots saved: bernoulli_growth.png, lemma_2_1_exact_residuals.png")


if __name__ == "__main__":
    main()
