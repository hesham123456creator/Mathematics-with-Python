import numpy as np
import mpmath as mp
import matplotlib.pyplot as plt


def beta(x):
    return (
        mp.digamma((x + 1) / 2) - mp.digamma(x / 2)
    ) / 2


def main():
    mp.mp.dps = 50
    xs = np.logspace(-8, 8, 500)

    log_ratio = []
    log_lower = []
    log_upper = []
    lower_margins = []
    upper_margins = []

    for value in xs:
        x = mp.mpf(str(value))
        b_lower = beta(1 + x / 2)
        b_upper = beta(x + 1)

        F = (
            mp.loggamma(1 + x / 2)
            - mp.loggamma(mp.mpf("0.5") + x / 2)
        )
        center = F + mp.log(mp.pi) / 2

        log_ratio.append(float(F))
        log_lower.append(float(x * b_lower / 2 - mp.log(mp.pi) / 2))
        log_upper.append(float(x * (mp.log(2) + b_upper) / 2
                               - mp.log(mp.pi) / 2))
        lower_margins.append(float(center - x * b_lower / 2))
        upper_margins.append(float(x * (mp.log(2) + b_upper) / 2
                                   - center))

    # Figure 1: logarithms of the lower bound, ratio, and upper bound.
    plt.figure(figsize=(9, 6))
    mask = xs <= 1e2
    plt.semilogx(xs[mask], np.array(log_lower)[mask], label="Logarithm of lower bound")
    plt.semilogx(xs[mask], np.array(log_ratio)[mask], label="Logarithm of Gamma ratio")
    plt.semilogx(xs[mask], np.array(log_upper)[mask], label="Logarithm of upper bound")
    plt.xlabel("x")
    plt.ylabel("Logarithmic value")
    plt.title("Nantomah (2019), Theorem 2.19: Bounds comparison (x <= 100)")
    plt.grid(True, which="both", alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(
        "special_functions/nielsen_beta_literature_2015_2026/"
        "nantomah_2019/theorem_2_19/theorem_2_19_bounds.png",
        dpi=300
    )
    plt.close()

    # Figure 2: strict inequality margins.
    plt.figure(figsize=(9, 6))
    plt.loglog(xs, lower_margins, label="Lower margin")
    plt.loglog(xs, upper_margins, label="Upper margin")
    plt.xlabel("x")
    plt.ylabel("Positive logarithmic margin")
    plt.title("Nantomah (2019), Theorem 2.19: Strict margins")
    plt.grid(True, which="both", alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(
        "special_functions/nielsen_beta_literature_2015_2026/"
        "nantomah_2019/theorem_2_19/theorem_2_19_margins.png",
        dpi=300
    )
    plt.close()

    print("Both figures generated successfully.")
    print("1. theorem_2_19_bounds.png")
    print("2. theorem_2_19_margins.png")


if __name__ == "__main__":
    main()
