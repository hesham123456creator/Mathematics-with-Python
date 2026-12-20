"""Numerical positivity study and visualization of the kernel in Lemma 2.3."""

from pathlib import Path

import mpmath as mp
import numpy as np
import matplotlib.pyplot as plt


OUTPUT_DIR = Path(__file__).resolve().parent
mp.mp.dps = 80


def kernel_phi(t, m):
    """Evaluate phi_m(t) using arbitrary-precision arithmetic."""

    polynomial = mp.mpf("0")

    for k in range(1, 2 * m + 1):
        coefficient = (
            2 * (mp.power(2, 2 * k) - 1) * mp.bernoulli(2 * k)
            / mp.factorial(2 * k)
        )
        polynomial += coefficient * t ** (2 * k - 1)

    return mp.exp(t) - 1 - (1 + mp.exp(t)) * polynomial


def normalized_kernel(t, m):
    """Return phi_m(t) / t**(4m+1)."""

    return kernel_phi(t, m) / t ** (4 * m + 1)


def main():
    print("=" * 70)
    print("LEMMA 2.3 — NUMERICAL KERNEL POSITIVITY")
    print("=" * 70)
    print(f"Working precision: {mp.mp.dps} decimal digits")

    t_values = np.linspace(0.05, 8.0, 500)

    plt.figure(figsize=(10, 6))

    for m in range(1, 6):
        normalized_values = []

        for t_float in t_values:
            t = mp.mpf(str(t_float))
            value = normalized_kernel(t, m)

            assert value > 0, (
                f"Numerical positivity failed for m={m}, t={t}"
            )

            normalized_values.append(float(value))

        plt.plot(
            t_values,
            normalized_values,
            label=rf"$m={m}$",
            linewidth=2,
        )

        print(f"m = {m}: positivity on 500 grid points: PASS")
        print(
            "   minimum normalized value =",
            f"{min(normalized_values):.12e}",
        )

    plt.xlabel(r"$t$", fontsize=12)
    plt.ylabel(
        r"$\varphi_m(t)/t^{4m+1}$",
        fontsize=12,
    )
    plt.title(
        r"Normalized kernel positivity in Lemma 2.3",
        fontsize=14,
    )
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()

    output_file = OUTPUT_DIR / "lemma_2_3_normalized_kernel.png"
    plt.savefig(output_file, dpi=300)
    plt.close()

    print("\nGraph saved to:")
    print(output_file)
    print("\nNUMERICAL GRID VERIFICATION: PASS")


if __name__ == "__main__":
    main()
