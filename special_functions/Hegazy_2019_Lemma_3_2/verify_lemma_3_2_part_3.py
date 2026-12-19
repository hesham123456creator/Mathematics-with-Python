import numpy as np
import matplotlib.pyplot as plt

s = 1 / np.sqrt(6)

def nu3(t):
    t = np.asarray(t, dtype=float)

    first = (s - 0.5) * (
        np.exp(2 * (1 + s) * t)
        - 1 - 2 * (1 + s) * t
        - 2 * (1 + s)**2 * t**2
    )

    second = (
        np.expm1(2 * t) / (2 * t)
        - 1 - t - (2 / 3) * t**2
    )

    third = -(s + 0.5) * (
        np.exp(2 * s * t)
        - 1 - 2 * s * t - 2 * s**2 * t**2
    )

    return 2 * t * (first + second + third)


t = np.linspace(0.01, 2.0, 1500)
values = nu3(t)

if not np.all(np.isfinite(values)):
    raise ArithmeticError("Non-finite values detected.")

if not np.all(values < 0):
    raise ArithmeticError("The computed graph contains nonnegative values.")

plt.figure(figsize=(9, 5.5))
plt.plot(t, values, linewidth=2, label=r"$\nu_3(t)$")
plt.axhline(0, linewidth=0.8, linestyle="--")
plt.xlabel(r"$t$")
plt.ylabel(r"$\nu_3(t)$")
plt.title(r"Kernel $\nu_3(t)$ — Hegazy et al. (2019), Lemma 3.2(3)")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()

plt.savefig("lemma_3_2_part3_kernel.png", dpi=300)
plt.close()

print("Graph saved: lemma_3_2_part3_kernel.png")
print("Interval: 0.01 <= t <= 2")
print("All sampled values are strictly negative.")
print("Minimum:", np.min(values))
print("Maximum:", np.max(values))
