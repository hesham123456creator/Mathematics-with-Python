from pathlib import Path

import mpmath as mp
import matplotlib.pyplot as plt


mp.mp.dps = 60
OUTPUT = Path(__file__).resolve().parent


def kernel_coefficients(m, s):
    """Exact positive-series coefficient d_{m,s}."""
    n = s + 4 * m - 1
    result = mp.mpf(s + 4 * m - 3) / (2 * mp.factorial(n))

    for j in range(1, m):
        k1 = 4 * j
        k2 = 4 * j + 2
        q = 4 * (m - j)

        first = (
            2 * (2**k1 - 1) * mp.bernoulli(k1)
            / (mp.factorial(k1) * mp.factorial(s + q))
        )
        second = (
            2 * (2**k2 - 1) * mp.bernoulli(k2)
            / (mp.factorial(k2) * mp.factorial(s + q - 2))
        )
        result += first + second

    return result


def kernel_value(m, t, terms=180):
    """Evaluate mu_m(t) using its positive power series."""
    total = mp.mpf("0")
    for s in range(terms):
        coefficient = kernel_coefficients(m, s)
        total += coefficient * t ** (s + 4 * m - 1)
    return total


def main():
    t_values = [10 ** (-2 + 3 * i / 250) for i in range(251)]
    orders = [1, 2, 3, 4]

    fig, ax = plt.subplots(figsize=(9, 6))
    for m in orders:
        values = [float(mp.log10(kernel_value(m, t))) for t in t_values]
        ax.plot(t_values, values, label=fr"$m={m}$")

    ax.set_xscale("log")
    ax.set_xlabel(r"$t$")
    ax.set_ylabel(r"$\log_{10}(\mu_m(t))$")
    ax.set_title(r"Positive kernel $\mu_m(t)$ for Lemma 2.4")
    ax.grid(True, which="both", alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig(OUTPUT / "positive_kernel_log_scale.png", dpi=300)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(9, 6))
    for m in orders:
        scaled = [
            float(kernel_value(m, t) / t ** (4 * m - 1))
            for t in t_values
        ]
        ax.plot(t_values, scaled, label=fr"$m={m}$")

    ax.set_xscale("log")
    ax.set_xlabel(r"$t$")
    ax.set_ylabel(r"$\mu_m(t)/t^{4m-1}$")
    ax.set_title("Scaled positive kernel near the origin")
    ax.grid(True, which="both", alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig(OUTPUT / "positive_kernel_scaled.png", dpi=300)
    plt.close(fig)

    print("PASS: kernel plots generated for m = 1, 2, 3, 4.")
    print("Saved: positive_kernel_log_scale.png")
    print("Saved: positive_kernel_scaled.png")


if __name__ == "__main__":
    main()
