from pathlib import Path
import csv

import mpmath as mp
import numpy as np
import matplotlib.pyplot as plt

mp.mp.dps = 60
OUT = Path(__file__).resolve().parent

def coefficient(n):
    return (2**(2*n) - 1) * mp.bernoulli(2*n) / n

def G(x):
    return mp.digamma((x + 1) / 2) - mp.digamma(x / 2)

def partial_sum(x, r):
    return 1 / x + mp.fsum(
        coefficient(n) / x**(2*n) for n in range(1, r + 1)
    )

def signed_remainder(x, r):
    return (-1)**r * (G(x) - partial_sum(x, r))

def L(r):
    return (2**(2*r + 2) - 1) * abs(mp.bernoulli(2*r + 2)) / (r + 1)

def M(r):
    return (2**(2*r + 4) - 1) * abs(mp.bernoulli(2*r + 4)) / (r + 2)

def N(r):
    return (2**(2*r + 6) - 1) * abs(mp.bernoulli(2*r + 6)) / (r + 3)

def Q(x, r):
    return x**2 * (L(r) - x**(2*r + 2) * signed_remainder(x, r))

def T(x, r):
    return x**2 * (M(r) - Q(x, r))

def main():
    print("THEOREM 2 — NUMERICAL VERIFICATION")
    print(f"mpmath precision: {mp.mp.dps} decimal digits")

    test_points = [mp.mpf(x) for x in (1, 2, 5, 10)]
    sign_pass = True

    with open(OUT / "numerical_results.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["x", "r", "signed_remainder"])

        for x in test_points:
            for r in range(1, 7):
                value = signed_remainder(x, r)
                writer.writerow([str(x), r, mp.nstr(value, 40)])
                if value <= 0:
                    sign_pass = False

    print(f"Positive signed remainders for r=1,...,6: {'PASS' if sign_pass else 'FAIL'}")

    derivative_pass = True
    print("\nNumerical derivative checks at x=2:")
    for r in range(1, 4):
        derivative = mp.diff(lambda x: signed_remainder(x, r), 2)
        print(f"r={r}: S'_r(2) = {mp.nstr(derivative, 30)}")
        if derivative >= 0:
            derivative_pass = False

    print(f"Negative derivative checks: {'PASS' if derivative_pass else 'FAIL'}")

    print("\nFirst asymptotic coefficient checks:")
    for r in range(1, 4):
        x = mp.mpf(500)
        scaled = x**(2*r + 2) * signed_remainder(x, r)
        print(
            f"r={r}: scaled remainder = {mp.nstr(scaled, 25)}, "
            f"L_r = {mp.nstr(L(r), 25)}"
        )

    print("\nSecond and third asymptotic coefficient checks:")
    for r in range(1, 4):
        x = mp.mpf(500)
        q_value = Q(x, r)
        t_value = T(x, r)
        print(
            f"r={r}: Q={mp.nstr(q_value, 22)} (M_r={mp.nstr(M(r), 22)}); "
            f"T={mp.nstr(t_value, 22)} (N_r={mp.nstr(N(r), 22)})"
        )

    # Plot positive signed remainders.
    x_values = np.linspace(0.5, 10.0, 500)
    plt.figure(figsize=(9, 6))

    for r in range(1, 4):
        y_values = [
            float(signed_remainder(mp.mpf(str(x)), r))
            for x in x_values
        ]
        plt.semilogy(x_values, y_values, label=fr"$S_{r}(x)$")

    plt.xlabel(r"$x$")
    plt.ylabel("Positive signed remainder")
    plt.title("Signed remainders in Theorem 2")
    plt.grid(True, which="both", linestyle=":")
    plt.legend()
    plt.tight_layout()
    plt.savefig(OUT / "signed_remainder_plot.png", dpi=300)
    plt.close()

    print("\nGraph saved: signed_remainder_plot.png")
    print("CSV saved: numerical_results.csv")

    if sign_pass and derivative_pass:
        print("\nNUMERICAL CHECKS: PASS")
    else:
        print("\nNUMERICAL CHECKS: REVIEW REQUIRED")

if __name__ == "__main__":
    main()
