import numpy as np
import matplotlib.pyplot as plt


def difference(x):
    return np.tanh(x) - np.sin(np.sqrt(2) * x) / np.sqrt(2)


# Main interval
x_main = np.linspace(0, 10, 2000)
d_main = difference(x_main)

# Near-origin interval
x_near = np.linspace(0, 0.5, 2000)
d_near = difference(x_near)

fig, axes = plt.subplots(1, 2, figsize=(13, 5))

axes[0].plot(x_main, d_main, label=r"$D(x)$")
axes[0].axhline(0, linestyle="--", linewidth=0.8)
axes[0].scatter([0], [0], zorder=3, label="Equality at x = 0")
axes[0].set_title("Difference on [0, 10]")
axes[0].set_xlabel("x")
axes[0].set_ylabel(r"$D(x)=\tanh x-\frac{1}{\sqrt{2}}\sin(\sqrt{2}x)$")
axes[0].grid(True)
axes[0].legend()

axes[1].plot(x_near[1:], d_near[1:], label=r"$D(x)$")
axes[1].axhline(0, linestyle="--", linewidth=0.8)
axes[1].set_title("Near-origin behavior")
axes[1].set_xlabel("x")
axes[1].set_ylabel("D(x)")
axes[1].grid(True)
axes[1].legend()

fig.suptitle("Numerical visualization of Lemma 2.13", fontsize=14)
fig.tight_layout()

fig.savefig("inequality_verification.png", dpi=300, bbox_inches="tight")
plt.show()

print("Plot saved: inequality_verification.png")
