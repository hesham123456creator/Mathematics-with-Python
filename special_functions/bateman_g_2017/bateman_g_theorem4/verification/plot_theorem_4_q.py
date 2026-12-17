
"""Plot q(x) and the sharp endpoint constants for Theorem 4."""

from pathlib import Path

import mpmath as mp
import numpy as np
import matplotlib.pyplot as plt

mp.mp.dps = 60

SCRIPT_DIR = Path(__file__).resolve().parent
OUTPUT_FILE = SCRIPT_DIR.parent / "plots" / "theorem_4_q_bounds.png"


def G(y):
    return mp.digamma((y + 1) / 2) - mp.digamma(y / 2)


def q(x):
    x = mp.mpf(x)
    return 1 / mp.expm1(G(x + 2)) - x


xs = np.logspace(-3, 3, 500)
qs = np.array([float(q(mp.mpf(str(x)))) for x in xs])

lower = 1.0
upper = float(4 / (mp.e**2 - 4))

fig, ax = plt.subplots(figsize=(9, 5.5))

ax.semilogx(
    xs,
    qs,
    label=r"$q(x)=1/(e^{G(x+2)}-1)-x$",
    linewidth=2,
)

ax.axhline(lower, linestyle="--", label=r"Lower limit: $1$")
ax.axhline(upper, linestyle="--", label=r"Upper limit: $4/(e^2-4)$")

ax.set_xlabel(r"$x$")
ax.set_ylabel(r"$q(x)$")
ax.set_title("Theorem 4: q(x) and its sharp endpoint limits")
ax.grid(True, which="both", alpha=0.3)
ax.legend()

fig.tight_layout()

OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(OUTPUT_FILE, dpi=220)
plt.close(fig)

print(f"Saved: {OUTPUT_FILE}")
print(f"Lower endpoint: {lower:.12f}")
print(f"Upper endpoint: {upper:.12f}")
