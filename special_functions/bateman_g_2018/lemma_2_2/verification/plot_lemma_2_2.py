import mpmath as mp
import numpy as np
import matplotlib.pyplot as plt

mp.mp.dps = 50


def G(h, x):
    h = mp.mpf(h)
    x = mp.mpf(x)
    return mp.digamma((x + h)/2) - mp.digamma(x/2)


h = mp.mpf("1")
m = 3

x_values = np.linspace(0.2, 5, 150)

lhs_values = []
rhs_values = []
errors = []

for x_float in x_values:
    x = mp.mpf(str(x_float))

    lhs = G(h, m*x)
    rhs = sum(
        G(h/m, x + mp.mpf(2)*r/m)
        for r in range(m)
    ) / m

    lhs_values.append(float(lhs))
    rhs_values.append(float(rhs))
    errors.append(float(abs(lhs-rhs)))

fig, axes = plt.subplots(2, 1, figsize=(9, 8))

axes[0].plot(x_values, lhs_values, label="Left-hand side")
axes[0].plot(x_values, rhs_values, "--",
             label="Right-hand side")
axes[0].set_title("Verification of Lemma 2.2 (h=1, m=3)")
axes[0].set_xlabel("x")
axes[0].set_ylabel("Function value")
axes[0].legend()
axes[0].grid(True)

axes[1].semilogy(
    x_values,
    np.maximum(errors, 1e-55)
)
axes[1].set_title("Absolute numerical difference")
axes[1].set_xlabel("x")
axes[1].set_ylabel("Absolute error")
axes[1].grid(True)

plt.tight_layout()

output = (
    "special_functions/bateman_g_2018/"
    "lemma_2_2/plots/lemma_2_2_verification.png"
)

plt.savefig(output, dpi=300)
plt.show()

print("Saved:", output)
