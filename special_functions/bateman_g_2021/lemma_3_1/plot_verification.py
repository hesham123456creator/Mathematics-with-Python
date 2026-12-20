import numpy as np
import mpmath as mp
import matplotlib.pyplot as plt

mp.mp.dps = 50

def M_L(x):
    x = mp.mpf(str(x))
    gamma_ratio = mp.gamma(x + mp.mpf("0.5")) / mp.gamma(x + 1)
    exponent = -(mp.atan(2 * mp.sqrt(2) * x) - mp.pi / 2) / (2 * mp.sqrt(2))
    return gamma_ratio * mp.sqrt(x) * mp.exp(exponent)

x_values = np.logspace(-3, 4, 500)
m_values = np.array([float(M_L(x)) for x in x_values])
gap_values = np.array([float(1 - M_L(x)) for x in x_values])
asymptotic_values = 3.0 / (2560.0 * x_values**5)

# Figure 1: Auxiliary function
plt.figure(figsize=(9, 5.5))
plt.semilogx(x_values, m_values, label=r"$M_L(x)$")
plt.axhline(1.0, linestyle="--", label=r"Limit: $1$")
plt.xlabel(r"$x$")
plt.ylabel(r"$M_L(x)$")
plt.title(r"Monotonicity and limiting behaviour of $M_L(x)$")
plt.grid(True, which="both", alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("special_functions/bateman_g_2021/lemma_3_1/M_L_function.png", dpi=300)
plt.close()

# Figure 2: Difference from the limiting value
plt.figure(figsize=(9, 5.5))
plt.loglog(x_values, gap_values, label=r"$1-M_L(x)$")
plt.loglog(
    x_values,
    asymptotic_values,
    "--",
    label=r"$3/(2560x^5)$"
)
plt.xlabel(r"$x$")
plt.ylabel("Difference from 1")
plt.title(r"Asymptotic decay of $1-M_L(x)$")
plt.grid(True, which="both", alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("special_functions/bateman_g_2021/lemma_3_1/M_L_asymptotic_gap.png", dpi=300)
plt.close()

print("PASS: Both graphical verification files were generated.")
print("  M_L_function.png")
print("  M_L_asymptotic_gap.png")
