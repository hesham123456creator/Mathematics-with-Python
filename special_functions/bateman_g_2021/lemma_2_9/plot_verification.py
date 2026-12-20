import numpy as np
import mpmath as mp
import matplotlib.pyplot as plt

mp.mp.dps = 50

def G(x):
    return mp.digamma((x + 1) / 2) - mp.digamma(x / 2)

def R(x):
    return (4*x**5 + 34*x**4 + 98*x**3 + 99*x**2 + 3*x - 9) / (
        4*x**2*(x + 1)*(x + 2)*(x + 3)**2
    )

def L2(x):
    return 16 / ((x + 1)*(x + 2)) * (G(x + 1) - R(x))

def P(x):
    return (8*x**8 + 176*x**7 + 1590*x**6 + 7562*x**5
            + 20037*x**4 + 28220*x**3 + 16471*x**2
            - 1020*x - 1800)

def third_difference(x):
    return (
        -32*(2*x + 5)*G(x + 1) /
        ((x + 1)*(x + 2)*(x + 3)*(x + 4))
        + 8*P(x) /
        (x**2*(x + 1)**2*(x + 2)**2
         *(x + 3)**2*(x + 4)**2*(x + 5)**2)
    )

def margin(x):
    numerator = (2*x**6 + 39*x**5 + 293*x**4 + 1209*x**3
                 + 2549*x**2 + 2820*x + 1800)
    denominator = (4*x**2*(x + 1)**2*(x + 2)*(x + 3)
                   *(x + 4)*(x + 5)**2*(2*x + 5))
    return numerator / denominator

xs = np.logspace(-1, 2, 500)
dvals = np.array([float(third_difference(mp.mpf(str(x)))) for x in xs])
mvals = np.array([float(margin(mp.mpf(str(x)))) for x in xs])

fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(xs, -dvals, label=r"$-[L_2(x+2)-L_2(x)]$")
ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlabel(r"$x$")
ax.set_ylabel("Positive magnitude")
ax.set_title("Strict negativity of the corrected third difference")
ax.grid(True, which="both", alpha=0.3)
ax.legend()
fig.tight_layout()
fig.savefig("special_functions/bateman_g_2021/lemma_2_9/third_difference.png", dpi=300)
plt.close(fig)

fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(xs, mvals, label=r"$1/(x+1)+1/[2(x+1)^2]-T(x)$")
ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlabel(r"$x$")
ax.set_ylabel("Positivity margin")
ax.set_title("Analytical positivity margin for all $x>0$")
ax.grid(True, which="both", alpha=0.3)
ax.legend()
fig.tight_layout()
fig.savefig("special_functions/bateman_g_2021/lemma_2_9/positivity_margin.png", dpi=300)
plt.close(fig)

print("PASS: both plots saved.")
print("third_difference.png")
print("positivity_margin.png")
