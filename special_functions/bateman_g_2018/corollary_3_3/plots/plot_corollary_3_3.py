import numpy as np
import matplotlib.pyplot as plt
import mpmath as mp

mp.mp.dps = 50


def G(h, x):
    return mp.digamma((x + h) / 2) - mp.digamma(x / 2)


h_values = [0.5, 1.0, 1.5]
x_values = np.logspace(-2, 3, 350)

fig, axes = plt.subplots(1, 2, figsize=(14, 5.5))

for h in h_values:
    g_values = np.array([float(G(mp.mpf(str(h)), mp.mpf(str(x))))
                         for x in x_values])
    lower_values = h / x_values
    difference = g_values - lower_values

    axes[0].plot(x_values, g_values, label=fr"$G_{{{h}}}(x)$")
    axes[0].plot(
        x_values, lower_values, "--",
        label=fr"${h}/x$"
    )
    axes[1].plot(
        x_values, difference,
        label=fr"$h={h}$"
    )

axes[0].set_xscale("log")
axes[0].set_yscale("log")
axes[0].set_xlabel(r"$x$")
axes[0].set_ylabel("Function value")
axes[0].set_title(r"$G_h(x)$ and its lower bound $h/x$")
axes[0].grid(True, which="both", alpha=0.3)
axes[0].legend()

axes[1].set_xscale("log")
axes[1].set_yscale("log")
axes[1].set_xlabel(r"$x$")
axes[1].set_ylabel(r"$G_h(x)-h/x$")
axes[1].set_title("Strict positivity of the difference")
axes[1].grid(True, which="both", alpha=0.3)
axes[1].legend()

fig.suptitle(
    r"Corollary 3.3: $G_h(x)>h/x$, for $x>0$, $0<h<2$",
    fontsize=14
)
fig.tight_layout()

output = (
    "special_functions/bateman_g_2018/"
    "corollary_3_3/plots/corollary_3_3_lower_bound.png"
)
fig.savefig(output, dpi=300, bbox_inches="tight")
plt.show()

print(f"Plot saved to: {output}")
