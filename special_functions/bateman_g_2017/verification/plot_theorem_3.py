import numpy as np
import mpmath as mp
import matplotlib.pyplot as plt

mp.mp.dps = 50

def G(x):
    return mp.digamma((x + 1) / 2) - mp.digamma(x / 2)

def M(mu, x):
    return mp.log1p(1 / (x + mu)) + 2 / (x * (x + 1))

def error_bound(x):
    return mp.log1p(1 / ((x + 1) * (x + 3)))

mus = [
    mp.mpf(1),
    mp.mpf("1.25"),
    mp.mpf("1.5"),
    mp.mpf("1.75"),
    mp.mpf(2),
]

xs = np.logspace(-2, 4, 500)
errors = {}
scaled_errors = {}

for mu in mus:
    err_values = []
    scaled_values = []

    for x_float in xs:
        x = mp.mpf(str(x_float))
        err = abs(G(x) - M(mu, x))
        err_values.append(float(err))
        scaled_values.append(float(x**2 * err))

    errors[float(mu)] = err_values
    scaled_errors[float(mu)] = scaled_values

bounds = [
    float(error_bound(mp.mpf(str(x))))
    for x in xs
]

# Figure 1: Absolute errors and published upper bound
plt.figure(figsize=(10, 6))

for mu in mus:
    plt.loglog(
        xs,
        errors[float(mu)],
        label=fr"$\mu={float(mu):g}$"
    )

plt.loglog(
    xs,
    bounds,
    "k--",
    linewidth=2,
    label="Published upper bound"
)

plt.xlabel(r"$x$")
plt.ylabel("Absolute error")
plt.title("Theorem 3: Absolute Error and Upper Bound")
plt.grid(True, which="both", alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig(
    "special_functions/bateman_g_2017/plots/theorem_3_absolute_error.png",
    dpi=300
)
plt.close()

# Figure 2: Scaled errors
plt.figure(figsize=(10, 6))

for mu in mus:
    plt.semilogx(
        xs,
        scaled_errors[float(mu)],
        label=fr"$\mu={float(mu):g}$"
    )

plt.xlabel(r"$x$")
plt.ylabel(r"$x^2|G(x)-M(\mu,x)|$")
plt.title("Theorem 3: Scaled Absolute Error")
plt.grid(True, which="both", alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig(
    "special_functions/bateman_g_2017/plots/theorem_3_scaled_error.png",
    dpi=300
)
plt.close()

print("THEOREM 3 PLOTS CREATED")
print(" - plots/theorem_3_absolute_error.png")
print(" - plots/theorem_3_scaled_error.png")
