import sympy as sp
import mpmath as mp
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# ---------------------------------------------------------
# Theorem 1: exact symbolic and numerical kernel verification
# ---------------------------------------------------------

mp.mp.dps = 80

OUTPUT = Path(__file__).resolve().parent
t = sp.symbols("t", positive=True)

# Exact expression for h(t)
h_sym = (
    -147 * sp.exp(3*t/2) * t**4
    + 147 * sp.exp(7*t/2) * t**4
    + 9600 * sp.exp(3*t/2) * t
    + 8640 * sp.exp(5*t/2) * t
    - 960 * sp.exp(7*t/2) * t
    + 16640 * sp.exp(3*t/2)
    - 17280 * sp.exp(5*t/2)
    + 640 * sp.exp(7*t/2)
    - 640 * sp.exp(2*t)
    + 640
)

# ---------------------------------------------------------
# 1. Exact Taylor expansion of h(t)
# ---------------------------------------------------------

print("\n1. EXACT TAYLOR EXPANSION")

h_series = sp.series(h_sym, t, 0, 12)
print(h_series)

expected_h6 = sp.Integer(153)
actual_h6 = sp.expand(h_series.removeO()).coeff(t, 6)

assert actual_h6 == expected_h6
print("PASS: coefficient of t^6 is exactly 153.")

# ---------------------------------------------------------
# 2. Exact Taylor expansion of the kernel
# ---------------------------------------------------------

print("\n2. EXACT KERNEL EXPANSION")

K_sym = h_sym * sp.exp(-3*t/2) / (
    8640 * (sp.exp(2*t) - 1)
)

K_series = sp.series(K_sym, t, 0, 7)
print(K_series)

expected_K5 = sp.Rational(17, 1920)
actual_K5 = sp.expand(K_series.removeO()).coeff(t, 5)

assert actual_K5 == expected_K5
print("PASS: coefficient of t^5 is exactly 17/1920.")

# ---------------------------------------------------------
# 3. Exact asymptotic behavior at infinity
# ---------------------------------------------------------

print("\n3. ASYMPTOTIC BEHAVIOR AT INFINITY")

# Divide h(t) by exp(7t/2)*t^4.
# The limit should be 147.
h_leading_limit = sp.limit(
    h_sym / (sp.exp(7*t/2) * t**4),
    t, sp.oo
)

print("Limit h(t)/(exp(7t/2)*t^4) =", h_leading_limit)
assert h_leading_limit == 147

# Corresponding kernel limit.
K_leading_limit = sp.limit(
    K_sym / t**4,
    t, sp.oo
)

print("Limit K(t)/t^4 =", K_leading_limit)
assert K_leading_limit == sp.Rational(49, 2880)

print("PASS: both asymptotic limits are exact.")

# ---------------------------------------------------------
# 4. High-precision numerical evaluation
# ---------------------------------------------------------

print("\n4. HIGH-PRECISION NUMERICAL CHECKS")

def h_mp(x):
    return (
        -147 * mp.exp(3*x/2) * x**4
        + 147 * mp.exp(7*x/2) * x**4
        + 9600 * mp.exp(3*x/2) * x
        + 8640 * mp.exp(5*x/2) * x
        - 960 * mp.exp(7*x/2) * x
        + 16640 * mp.exp(3*x/2)
        - 17280 * mp.exp(5*x/2)
        + 640 * mp.exp(7*x/2)
        - 640 * mp.exp(2*x)
        + 640
    )

def K_mp(x):
    return (
        h_mp(x) * mp.exp(-3*x/2)
        / (8640 * mp.expm1(2*x))
    )

test_points = [
    mp.mpf("0.01"),
    mp.mpf("0.05"),
    mp.mpf("0.1"),
    mp.mpf("0.5"),
    mp.mpf("1"),
    mp.mpf("2"),
    mp.mpf("5"),
    mp.mpf("8"),
]

for x in test_points:
    hv = h_mp(x)
    kv = K_mp(x)

    print(
        f"t={mp.nstr(x, 5):>6}  "
        f"h(t)={mp.nstr(hv, 12):>18}  "
        f"K(t)={mp.nstr(kv, 12):>18}"
    )

    assert hv > 0
    assert kv > 0

print("PASS: h(t) and K(t) are positive at all test points.")

# ---------------------------------------------------------
# 5. Generate graphs
# ---------------------------------------------------------

print("\n5. GENERATING GRAPHS")

# Start away from zero to avoid cancellation in direct
# evaluation of the exponential expression for h(t).
grid = np.linspace(0.02, 8.0, 500)

h_values = []
K_values = []

for x in grid:
    xx = mp.mpf(str(x))
    h_values.append(float(h_mp(xx)))
    K_values.append(float(K_mp(xx)))

h_values = np.array(h_values)
K_values = np.array(K_values)

# Graph of h(t)
plt.figure(figsize=(9, 5))
plt.semilogy(grid, h_values)
plt.xlabel("t")
plt.ylabel("h(t)")
plt.title("Theorem 1: Positivity of h(t)")
plt.grid(True, which="both", alpha=0.3)
plt.tight_layout()

h_file = OUTPUT / "theorem_1_h_positive.png"
plt.savefig(h_file, dpi=300)
plt.close()

# Graph of K(t)
plt.figure(figsize=(9, 5))
plt.semilogy(grid, K_values)
plt.xlabel("t")
plt.ylabel("K(t)")
plt.title("Theorem 1: Positivity of the Laplace Kernel")
plt.grid(True, which="both", alpha=0.3)
plt.tight_layout()

K_file = OUTPUT / "theorem_1_kernel_positive.png"
plt.savefig(K_file, dpi=300)
plt.close()

print("Saved:", h_file.name)
print("Saved:", K_file.name)

print("\nALL SYMBOLIC AND NUMERICAL CHECKS PASSED.")
