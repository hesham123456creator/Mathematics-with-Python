import numpy as np
import matplotlib.pyplot as plt


def p3(x):
    return x - x**3 / 3 + 2 * x**5 / 15


def p4(x):
    return p3(x) - 17 * x**7 / 315


# Positive x: P_4(x) < tanh(x) < P_3(x)
x_pos = np.linspace(0, 2, 800)

plt.figure(figsize=(9, 6))
plt.plot(x_pos, np.tanh(x_pos), label=r"$\tanh x$", linewidth=2.5)
plt.plot(x_pos, p4(x_pos), "--", label=r"$P_4(x)$ (lower bound)", linewidth=2)
plt.plot(x_pos, p3(x_pos), "--", label=r"$P_3(x)$ (upper bound)", linewidth=2)
plt.xlabel(r"$x$")
plt.ylabel("Function value")
plt.title(r"Lemma 2.6: Bounds for $\tanh x$ on $x \geq 0$")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig(
    "special_functions/bateman_g_2021/lemma_2_6/lemma_2_6_positive_bounds.png",
    dpi=300,
)
plt.close()


# Negative x: P_4(x) > tanh(x) > P_3(x)
x_neg = np.linspace(-2, 0, 800)

plt.figure(figsize=(9, 6))
plt.plot(x_neg, np.tanh(x_neg), label=r"$\tanh x$", linewidth=2.5)
plt.plot(x_neg, p4(x_neg), "--", label=r"$P_4(x)$ (upper bound)", linewidth=2)
plt.plot(x_neg, p3(x_neg), "--", label=r"$P_3(x)$ (lower bound)", linewidth=2)
plt.xlabel(r"$x$")
plt.ylabel("Function value")
plt.title(r"Lemma 2.6: Reversed Bounds for $\tanh x$ on $x \leq 0$")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig(
    "special_functions/bateman_g_2021/lemma_2_6/lemma_2_6_negative_bounds.png",
    dpi=300,
)
plt.close()

print("PASS: both Lemma 2.6 plots were generated.")
print("Positive-x plot: lemma_2_6_positive_bounds.png")
print("Negative-x plot: lemma_2_6_negative_bounds.png")
