#!/usr/bin/env python3
"""High-precision numerical checks for the corrected Theorem 1 remainder.

The script compares theta_m(x) obtained from the digamma formula with an
independent integral of the exact remainder kernel, for m=1,...,4.
These are numerical checks, not the proof of the all-m inequality.
"""
import csv
import mpmath as mp
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

OUT = Path(__file__).resolve().parent
mp.mp.dps = 70


def G(x):
    return mp.digamma((x + 1) / 2) - mp.digamma(x / 2)


def truncation(x, m):
    return 1 / x + mp.fsum(
        (2**(2*n) - 1) * mp.bernoulli(2*n) / (n * x**(2*n))
        for n in range(1, m + 1)
    )


def theta_digamma(x, m):
    c_next = ((2**(2*m + 2) - 1) * mp.bernoulli(2*m + 2)
              / ((m + 1) * x**(2*m + 2)))
    return (G(x) - truncation(x, m)) / c_next


def remainder_kernel(t, m):
    # Equivalent exact remainder from the finite tanh expansion.
    # This avoids slow direct summation of the infinite partial-fraction series.
    polynomial = mp.fsum(
        2 * (2**(2*n) - 1) * mp.bernoulli(2*n)
        / mp.factorial(2*n) * t**(2*n - 1)
        for n in range(1, m + 1)
    )
    return (-1)**m * (mp.tanh(t / 2) - polynomial)


def theta_integral(x, m):
    norm = ((m + 1) * x**(2*m + 2) /
            ((2**(2*m + 2) - 1) * abs(mp.bernoulli(2*m + 2))))
    integral = mp.quad(
        lambda t: remainder_kernel(t, m) * mp.exp(-x*t),
        [0, 1, mp.inf]
    )
    return norm * integral


def main():
    test_x = [mp.mpf(v) for v in
              ("0.1", "0.5", "1", "2", "5", "10", "20")]
    rows = []
    max_diff = mp.mpf(0)
    bounds_pass = True
    integral_pass = True

    for m in range(1, 5):
        for x in test_x:
            td = theta_digamma(x, m)
            ti = theta_integral(x, m)
            diff = abs(td - ti)
            max_diff = max(max_diff, diff)
            bounds_pass &= (0 < td < 1)
            integral_pass &= (diff < mp.mpf('1e-55'))
            rows.append({
                "m": m,
                "x": mp.nstr(x, 12),
                "theta_digamma": mp.nstr(td, 30),
                "theta_integral": mp.nstr(ti, 30),
                "absolute_difference": mp.nstr(diff, 12),
                "0_lt_theta_lt_1": str(0 < td < 1),
            })

    with (OUT / "numerical_verification.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    # Plot on a logarithmic x-axis.
    x_plot = np.geomspace(0.1, 30, 240)
    plt.figure(figsize=(9, 5.5))
    for m in range(1, 5):
        y_plot = [float(theta_digamma(mp.mpf(str(x)), m)) for x in x_plot]
        plt.plot(x_plot, y_plot, label=fr"$\theta_{m}(x)$")
    plt.axhline(0, linewidth=0.8)
    plt.axhline(1, linestyle="--", linewidth=0.9)
    plt.xscale("log")
    plt.xlabel("$x$ (logarithmic scale)")
    plt.ylabel(r"$\theta_m(x)$")
    plt.title(r"Bateman $G$-function: normalized remainder parameters")
    plt.ylim(0, 1.03)
    plt.grid(True, which="both")
    plt.legend()
    plt.tight_layout()
    plt.savefig(OUT / "theta_remainder_plot.png", dpi=300)
    plt.close()

    with (OUT / "verification_summary.txt").open("w") as f:
        f.write("Precision: 70 decimal digits\n")
        f.write("m values: 1, 2, 3, 4\n")
        f.write("x values: 0.1, 0.5, 1, 2, 5, 10, 20\n")
        f.write(f"Maximum digamma/integral difference: {mp.nstr(max_diff, 12)}\n")
        f.write(f"All sampled theta values in (0,1): {bounds_pass}\n")
        f.write(f"Independent integral cross-check threshold 1e-55: {integral_pass}\n")
        f.write("Reminder: finite numerical sampling does not prove the universal inequalities.\n")

    print("Numerical verification completed.")
    print("Maximum absolute difference:", mp.nstr(max_diff, 12))
    print("All sampled theta values in (0,1):", bounds_pass)
    print("Independent integral cross-check passed:", integral_pass)
    print("Files written to:", OUT)


if __name__ == "__main__":
    main()
