import numpy as np
import mpmath as mp
import matplotlib.pyplot as plt

mp.mp.dps = 50

sqrt23 = mp.sqrt(mp.mpf(2) / 3)
theta1 = mp.root(91 + 63 * mp.sqrt(2), 3)
theta2 = mp.root(91 - 63 * mp.sqrt(2), 3)

a = (theta1 + theta2 - 5) / 9
b = a + 1
c = (theta1**2 + theta2**2 + 2*theta1 + 2*theta2 - 21) / 54

def G(x):
    x = mp.mpf(x)
    return mp.digamma((x + 1)/2) - mp.digamma(x/2)

def lower_bound(x):
    return mp.log(1 + 1/(x + sqrt23)) + (1 + sqrt23)/(x*(x + 1))

def upper_bound(x):
    return mp.log(1 + 1/(x - sqrt23)) + (1 - sqrt23)/(x*(x + 1))

def approximation_bound(x):
    return mp.log(1 + 1/(x + a)) + b/(x*(x + c))

def gaps(x):
    gx = G(x)
    return (
        gx - lower_bound(x),
        upper_bound(x) - gx,
        approximation_bound(x) - gx
    )

# Test the three inequalities on their respective domains.
xs_lower = np.geomspace(0.02, 100, 500)
xs_upper = np.geomspace(float(sqrt23) + 1e-4, 100, 500)
xs_part2 = np.geomspace(0.02, 100, 500)

lower_gaps = [float(gaps(x)[0]) for x in xs_lower]
upper_gaps = [float(gaps(x)[1]) for x in xs_upper]
part2_gaps = [float(gaps(x)[2]) for x in xs_part2]

print("Hegazy (2019), Lemma 3.3")
print("=" * 55)
print(f"a = {mp.nstr(a, 20)}")
print(f"b = {mp.nstr(b, 20)}")
print(f"c = {mp.nstr(c, 20)}")
print()
print("Part 1 lower bound:")
print("  Minimum sampled gap =", min(lower_gaps))
print("  PASS =", all(v > 0 for v in lower_gaps))
print()
print("Part 1 upper bound:")
print("  Minimum sampled gap =", min(upper_gaps))
print("  PASS =", all(v > 0 for v in upper_gaps))
print()
print("Part 2 upper bound:")
print("  Minimum sampled gap =", min(part2_gaps))
print("  PASS =", all(v > 0 for v in part2_gaps))

fig, axes = plt.subplots(1, 3, figsize=(16, 4.8))

plots = [
    (axes[0], xs_lower, lower_gaps, "Part 1: lower bound"),
    (axes[1], xs_upper, upper_gaps, "Part 1: upper bound"),
    (axes[2], xs_part2, part2_gaps, "Part 2: upper bound"),
]

for ax, xvals, values, title in plots:
    ax.semilogx(xvals, values)
    ax.axhline(0, linestyle="--")
    ax.set_title(title)
    ax.set_xlabel("x")
    ax.set_ylabel("Positive difference")
    ax.grid(True)

fig.suptitle("Hegazy (2019), Lemma 3.3 — Numerical verification")
fig.tight_layout()

output = "special_functions/Hegazy_2019_Lemma_3_2/lemma_3_3_verification.png"
fig.savefig(output, dpi=200, bbox_inches="tight")
print()
print("Graph saved:", output)
