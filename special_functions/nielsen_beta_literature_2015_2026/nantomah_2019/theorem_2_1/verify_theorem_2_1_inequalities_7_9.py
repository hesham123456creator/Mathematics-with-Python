"""Numerical screening and plot for Nantomah (2019), Theorem 2.1 (7)-(9).

The analytical proofs are recorded in theorem_2_1_inequalities_7_9.md.
This script performs high-precision finite-grid checks; it is not an
interval-arithmetic proof.
"""
from pathlib import Path

import mpmath as mp
import numpy as np
import matplotlib.pyplot as plt

mp.mp.dps = 60


def beta(x):
    return (mp.digamma((x + 1) / 2) - mp.digamma(x / 2)) / 2


def beta_prime(x):
    return (
        mp.polygamma(1, (x + 1) / 2)
        - mp.polygamma(1, x / 2)
    ) / 4


def beta_second(x):
    return (
        mp.polygamma(2, (x + 1) / 2)
        - mp.polygamma(2, x / 2)
    ) / 8


def F(x):
    y = x + 1
    return beta_prime(y) * mp.exp(beta(y))


def F_prime(x):
    y = x + 1
    return mp.exp(beta(y)) * (beta_second(y) + beta_prime(y) ** 2)


def main():
    xs = [
        mp.mpf(10) ** (-8 + 16 * i / 1999)
        for i in range(2000)
    ]

    margins_7_lower = [beta(x) - 1 / (2 * x) for x in xs]
    margins_7_upper = [1 / x - beta(x) for x in xs]
    margins_8_lower = [beta_prime(x) + 1 / x**2 for x in xs]
    margins_8_upper = [-1 / (2 * x**2) - beta_prime(x) for x in xs]
    margins_9_lower = [F(x) + mp.pi**2 / 6 for x in xs]
    margins_9_upper = [-F(x) for x in xs]
    derivative_values = [F_prime(x) for x in xs]

    checks = {
        "(7) lower margin": min(margins_7_lower),
        "(7) upper margin": min(margins_7_upper),
        "(8) lower margin": min(margins_8_lower),
        "(8) upper margin": min(margins_8_upper),
        "(9) lower margin": min(margins_9_lower),
        "(9) upper margin": min(margins_9_upper),
        "F'(x)": min(derivative_values),
    }

    print("Precision: 60 decimal digits")
    print("Grid: 2,000 logarithmic points on [1e-8, 1e8]")
    for label, value in checks.items():
        print(f"{label:20s}: {mp.nstr(value, 18)}")
    print("All sampled quantities positive:", all(v > 0 for v in checks.values()))

    xplot = np.logspace(-4, 3, 700)
    fplot = np.array([float(F(mp.mpf(str(v)))) for v in xplot])

    plt.figure(figsize=(8, 5))
    plt.semilogx(
        xplot,
        fplot,
        label=r"$F(x)=\beta'(x+1)e^{\beta(x+1)}$",
    )
    plt.axhline(-np.pi**2 / 6, linestyle="--", label=r"$-\pi^2/6$")
    plt.axhline(0, linestyle=":", label="0")
    plt.xlabel("x")
    plt.ylabel("F(x)")
    plt.title("Numerical verification of inequality (9)")
    plt.grid(True, which="both")
    plt.legend()
    plt.tight_layout()

    output = Path(__file__).with_name("theorem_2_1_inequality_9.png")
    plt.savefig(output, dpi=180)
    print("Saved plot:", output)


if __name__ == "__main__":
    main()
