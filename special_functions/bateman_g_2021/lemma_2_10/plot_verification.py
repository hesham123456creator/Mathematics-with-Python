import mpmath as mp
import numpy as np
import matplotlib.pyplot as plt


mp.mp.dps = 50


def bateman_g(x):
    return mp.digamma((x + 1) / 2) - mp.digamma(x / 2)


def q_function(x):
    return 1 / (bateman_g(x) - 1 / x) - 2 * x**2


x_values = np.logspace(-4, 4, 600)
q_values = np.array([
    float(q_function(mp.mpf(str(x)))) for x in x_values
])

fig, ax = plt.subplots(figsize=(9, 5.5))

ax.semilogx(x_values, q_values, linewidth=2,
            label=r"$q(x)=\frac{1}{G(x)-1/x}-2x^2$")
ax.axhline(0, linestyle="--", linewidth=1.2, label=r"$q=0$")
ax.axhline(1, linestyle="--", linewidth=1.2, label=r"$q=1$")

ax.set_xlabel(r"$x$")
ax.set_ylabel(r"$q(x)$")
ax.set_title("Lemma 2.10: Auxiliary Function and Sharp Endpoint Limits")
ax.grid(True, which="both", alpha=0.3)
ax.legend()
ax.set_ylim(-0.05, 1.05)

fig.tight_layout()
fig.savefig(
    "special_functions/bateman_g_2021/lemma_2_10/"
    "q_function_verification.png",
    dpi=300
)
plt.show()
