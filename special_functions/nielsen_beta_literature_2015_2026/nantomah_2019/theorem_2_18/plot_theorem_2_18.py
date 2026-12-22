import mpmath as mp
import numpy as np
import matplotlib.pyplot as plt


mp.mp.dps = 80


def beta_nielsen(t):
    return mp.mpf("0.5") * (
        mp.digamma((t + 1) / 2) - mp.digamma(t / 2)
    )


def logarithmic_quantities(x):
    x = mp.mpf(str(x))

    log_ratio = (
        mp.loggamma(x / 2 + 1)
        - mp.loggamma(x / 2 + mp.mpf("0.5"))
    )

    log_lower = x * beta_nielsen(x + 1) - mp.log(mp.pi) / 2
    log_upper = x * mp.log(2) - mp.log(mp.pi) / 2

    return log_lower, log_ratio, log_upper


def logarithmic_margins(x):
    log_lower, log_ratio, log_upper = logarithmic_quantities(x)
    return log_ratio - log_lower, log_upper - log_ratio


def main():
    # Figure 1: logarithms of the three quantities.
    x_bounds = np.geomspace(1e-3, 10, 500)

    lower_values = []
    ratio_values = []
    upper_values = []

    for x in x_bounds:
        lower, ratio, upper = logarithmic_quantities(x)
        lower_values.append(float(lower))
        ratio_values.append(float(ratio))
        upper_values.append(float(upper))

    plt.figure(figsize=(9, 6))
    plt.plot(x_bounds, lower_values, label="Logarithm of lower bound")
    plt.plot(x_bounds, ratio_values, label="Logarithm of gamma ratio")
    plt.plot(x_bounds, upper_values, label="Logarithm of upper bound")
    plt.xscale("log")
    plt.xlabel("x")
    plt.ylabel("Logarithmic value")
    plt.title("Nantomah (2019), Theorem 2.18: Bounds Comparison")
    plt.grid(True, which="both", alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig("theorem_2_18_bounds.png", dpi=300)
    plt.close()

    # Figure 2: strict logarithmic margins on the full test interval.
    x_margins = np.geomspace(1e-8, 1e8, 500)

    lower_margins = []
    upper_margins = []

    for x in x_margins:
        lower_margin, upper_margin = logarithmic_margins(x)
        lower_margins.append(float(lower_margin))
        upper_margins.append(float(upper_margin))

    plt.figure(figsize=(9, 6))
    plt.plot(x_margins, lower_margins, label="Lower logarithmic margin")
    plt.plot(x_margins, upper_margins, label="Upper logarithmic margin")
    plt.xscale("log")
    plt.yscale("log")
    plt.xlabel("x")
    plt.ylabel("Logarithmic margin")
    plt.title("Nantomah (2019), Theorem 2.18: Strict Margins")
    plt.grid(True, which="both", alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig("theorem_2_18_margins.png", dpi=300)
    plt.close()

    print("Graphs generated successfully:")
    print("1. theorem_2_18_bounds.png")
    print("2. theorem_2_18_margins.png")


if __name__ == "__main__":
    main()
