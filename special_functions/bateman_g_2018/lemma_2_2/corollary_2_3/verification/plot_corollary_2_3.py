import mpmath as mp
import numpy as np
import matplotlib.pyplot as plt

mp.mp.dps = 50


def G(h, x):
    return mp.digamma((x + h) / 2) - mp.digamma(x / 2)


h = mp.mpf("1")
m = 3
x_values = np.linspace(0.2, 5.0, 250)

lhs_values = []
rhs_correct_values = []
rhs_printed_values = []
correct_errors = []
printed_errors = []

for xv in x_values:
    x = mp.mpf(str(xv))

    lhs = G(h, m * x)

    rhs_correct = sum(
        G(h / m, x + mp.mpf(2) * r / m)
        for r in range(m)
    ) / m

    rhs_printed = sum(
        G(1, x + mp.mpf(2) * r / m)
        for r in range(m)
    ) / m

    lhs_values.append(float(lhs))
    rhs_correct_values.append(float(rhs_correct))
    rhs_printed_values.append(float(rhs_printed))
    correct_errors.append(float(abs(lhs - rhs_correct)))
    printed_errors.append(float(abs(lhs - rhs_printed)))

lhs_values = np.array(lhs_values)
rhs_correct_values = np.array(rhs_correct_values)
rhs_printed_values = np.array(rhs_printed_values)

fig, axes = plt.subplots(2, 1, figsize=(10, 8))

axes[0].plot(x_values, lhs_values, label="LHS: G(mx)")
axes[0].plot(
    x_values, rhs_correct_values, "--",
    label="Correct RHS: parameter 1/m"
)
axes[0].plot(
    x_values, rhs_printed_values, ":",
    label="Printed RHS: parameter 1"
)
axes[0].set_title("Corollary 2.3: Comparison of Both Formulas")
axes[0].set_xlabel("x")
axes[0].set_ylabel("Function value")
axes[0].legend()
axes[0].grid(True)

axes[1].semilogy(
    x_values,
    np.maximum(correct_errors, 1e-55),
    label="Corrected identity: absolute error"
)
axes[1].plot(
    x_values,
    printed_errors,
    label="Printed formula: absolute difference"
)
axes[1].set_title("Numerical Discrepancy")
axes[1].set_xlabel("x")
axes[1].set_ylabel("Absolute difference")
axes[1].legend()
axes[1].grid(True)

plt.tight_layout()
plt.savefig(
    "corollary_2_3/plots/corollary_2_3_comparison.png",
    dpi=300
)
plt.show()
