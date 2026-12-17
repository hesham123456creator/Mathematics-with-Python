"""Research plots for Bateman G-function Theorem 5."""

from pathlib import Path

import numpy as np
import mpmath as mp
import matplotlib.pyplot as plt

mp.mp.dps = 50

BASE = Path(__file__).resolve().parents[1]
PLOT_DIR = BASE / "plots"
PLOT_DIR.mkdir(parents=True, exist_ok=True)

X1 = 2.6925094


def G(x):
    return mp.digamma((x + 1) / 2) - mp.digamma(x / 2)


def A(x):
    return -2 / (x * (x + 1)) + 1 / x + 1 / (2 * x**2)


def B(x):
    return 2 * G(x) - 2 / (x * (x + 1)) - 1 / x - 1 / (2 * x**2)


def L(x):
    return 1 / mp.expm1(A(x)) - x


def U(x):
    return 1 / mp.expm1(B(x)) - x


def M(mu, x):
    return mp.log1p(1 / (x + mu)) + 2 / (x * (x + 1))


# Logarithmically spaced points, starting strictly above x1.
x_values = np.geomspace(2.70, 1000, 350)

lower = []
upper = []
midpoint = []
approx_error = []
reference_error = []

for xv in x_values:
    x = mp.mpf(str(xv))
    lo = L(x)
    hi = U(x)
    mu = (lo + hi) / 2

    lower.append(float(lo))
    upper.append(float(hi))
    midpoint.append(float(mu))

    approx_error.append(float(abs(G(x) - M(mu, x))))
    reference_error.append(
        float(abs(G(x) - 1 / x - 1 / (2 * x**2)))
    )

upper_bound = float(4 / (mp.e**2 - 4))

# Plot 1: admissible interval.
fig, ax = plt.subplots(figsize=(9, 5.5))

ax.fill_between(
    x_values, lower, upper, alpha=0.18, label=r"$I_x=(L(x),U(x))$"
)
ax.plot(x_values, lower, label=r"$L(x)$")
ax.plot(x_values, upper, label=r"$U(x)$")
ax.plot(x_values, midpoint, "--", label=r"Midpoint $\mu(x)$")
ax.axhline(1, linestyle=":", label=r"$1$")
ax.axhline(
    upper_bound,
    linestyle=":",
    label=r"$4/(e^2-4)$",
)

ax.set_xscale("log")
ax.set_xlabel(r"$x$")
ax.set_ylabel(r"Parameter $\mu$")
ax.set_title("Theorem 5: Admissible Parameter Interval")
ax.grid(True, which="both", alpha=0.3)
ax.legend()
fig.tight_layout()

fig.savefig(PLOT_DIR / "theorem_5_admissible_interval.png", dpi=300)
plt.close(fig)

# Plot 2: direct error comparison.
fig, ax = plt.subplots(figsize=(9, 5.5))

ax.loglog(
    x_values, approx_error, label=r"$|e_{\mu(x)}(x)|$"
)
ax.loglog(
    x_values, reference_error, "--",
    label=r"$|G(x)-1/x-1/(2x^2)|$"
)

ax.set_xlabel(r"$x$")
ax.set_ylabel("Absolute error")
ax.set_title("Theorem 5: Approximation Error Comparison")
ax.grid(True, which="both", alpha=0.3)
ax.legend()
fig.tight_layout()

fig.savefig(PLOT_DIR / "theorem_5_error_comparison.png", dpi=300)
plt.close(fig)

print("PASS: Both research plots generated.")
print(f"Output directory: {PLOT_DIR}")
