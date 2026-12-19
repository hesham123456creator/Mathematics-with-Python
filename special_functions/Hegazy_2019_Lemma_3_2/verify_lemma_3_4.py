import mpmath as mp
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

mp.mp.dps = 60

SQRT23 = mp.sqrt(mp.mpf(2) / 3)
C = 1 / (6 * mp.sqrt(6))


def G(x):
    return mp.digamma((x + 1) / 2) - mp.digamma(x / 2)


def lower_gap(x):
    lower = (
        mp.log(1 + 1 / (x + SQRT23))
        + (1 + SQRT23) / (x * (x + 1))
        + C / x**4
    )
    return G(x) - lower


def upper_gap(x):
    upper = (
        mp.log(1 + 1 / (x - SQRT23))
        + (1 - SQRT23) / (x * (x + 1))
        - C / x**4
    )
    return upper - G(x)


lower_x = np.geomspace(2, 100, 600)
upper_x = np.geomspace(float(SQRT23) + 1e-4, 100, 600)

lower_values = [lower_gap(mp.mpf(str(x))) for x in lower_x]
upper_values = [upper_gap(mp.mpf(str(x))) for x in upper_x]

min_lower = min(lower_values)
min_upper = min(upper_values)

print("Hegazy et al. (2019), Lemma 3.4")
print("=" * 55)
print(f"Precision: {mp.mp.dps} decimal digits")
print(f"Lower domain sampled: [2, 100]")
print(f"Upper domain sampled: (sqrt(2/3)+1e-4, 100]")
print("Number of points per inequality: 600")
print()
print("Lower bound:")
print(f"  Minimum sampled gap = {mp.nstr(min_lower, 25)}")
print(f"  PASS = {min_lower > 0}")
print()
print("Upper bound:")
print(f"  Minimum sampled gap = {mp.nstr(min_upper, 25)}")
print(f"  PASS = {min_upper > 0}")

fig, axes = plt.subplots(1, 2, figsize=(13, 5))

axes[0].plot(lower_x, [float(v) for v in lower_values])
axes[0].set_xscale("log")
axes[0].set_yscale("log")
axes[0].set_title("Lemma 3.4: Lower-bound gap")
axes[0].set_xlabel("x")
axes[0].set_ylabel("G(x) - lower bound")
axes[0].grid(True, alpha=0.3)

axes[1].plot(upper_x, [float(v) for v in upper_values])
axes[1].set_xscale("log")
axes[1].set_yscale("log")
axes[1].set_title("Lemma 3.4: Upper-bound gap")
axes[1].set_xlabel("x")
axes[1].set_ylabel("Upper bound - G(x)")
axes[1].grid(True, alpha=0.3)

fig.tight_layout()

output = Path(__file__).parent / "lemma_3_4_verification.png"
fig.savefig(output, dpi=200)
print(f"\nGraph saved: {output}")
