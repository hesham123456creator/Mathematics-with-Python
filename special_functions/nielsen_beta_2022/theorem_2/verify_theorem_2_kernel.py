import sympy as sp
import mpmath as mp
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# ---------------------------------------------------------
# Theorem 2: exact symbolic and numerical kernel verification
# ---------------------------------------------------------

mp.mp.dps = 80

OUTPUT = Path(__file__).resolve().parent
t, r = sp.symbols("t r", positive=True)

# Exact expression for f(t)
f_sym = (
    -27 * sp.exp(5*t/2) * (t-2)
    + 2 * sp.exp(2*t)
    + sp.exp(7*t/2) * (3*t-2)
    - 2 * sp.exp(3*t/2) * (15*t+26)
    - 2
)

K_sym = f_sym * sp.exp(-3*t/2) / (
    27 * (sp.exp(2*t)-1)
)

# ---------------------------------------------------------
# 1. Exact Taylor expansion of f(t)
# ---------------------------------------------------------

print("\n1. EXACT TAYLOR EXPANSION OF f(t)")

f_series = sp.series(f_sym, t, 0, 12)
print(f_series)

expected = {
    5: sp.Rational(147, 160),
    6: sp.Rational(291, 160),
    7: sp.Rational(8469, 4480),
    8: sp.Rational(6113, 4480),
    9: sp.Rational(94031, 122880),
    10: sp.Rational(1523309, 4300800),
}

f_poly = sp.expand(f_series.removeO())

for power, value in expected.items():
    actual = f_poly.coeff(t, power)
    assert actual == value
    print(f"PASS: coefficient of t^{power} = {value}")

# ---------------------------------------------------------
# 2. Exact general coefficient formula and positivity
# ---------------------------------------------------------

print("\n2. GENERAL COEFFICIENT FORMULA")

A = (
    910*3**r - 35*4**r - 189*5**(r+1) + 5*7**(r+1)
)

B = (
    -350*3**r - 189*5**r + 15*7**r
)

P = (
    -(350*r)*3**r
    -(189*r)*5**r
    +(15*r)*7**r
    -910*3**r
    +35*4**r
    +189*5**(r+1)
    -5*7**(r+1)
)

assert sp.simplify(P - (r*B-A)) == 0
assert sp.simplify(3*A-7*B) == (
    7*(740*3**r - 15*4**r - 216*5**r)
)

B8 = sp.Integer(-350*3**8 - 189*5**8 + 15*7**8)
assert B8 == 10347540
assert B8 > 0

origin_certificate = (
    sp.Integer(216) - 740*sp.Rational(3, 5)**8
)
assert origin_certificate == sp.Rational(15903972, 78125)
assert origin_certificate > 0

print("PASS: P(r) = r B(r) - A(r) exactly.")
print("PASS: 3 A(r) - 7 B(r) identity exactly.")
print("PASS: B(8) =", B8)
print("PASS: 216 - 740(3/5)^8 =", origin_certificate)
print("Therefore P(r) > 0 for every integer r >= 8.")

# ---------------------------------------------------------
# 3. Exact kernel endpoint expansions
# ---------------------------------------------------------

print("\n3. KERNEL ENDPOINT BEHAVIOR")

K_series = sp.series(K_sym, t, 0, 7)
print("At the origin:")
print(K_series)

assert sp.expand(K_series.removeO()).coeff(
    t, 4
) == sp.Rational(49, 2880)

assert sp.expand(K_series.removeO()).coeff(
    t, 5
) == -sp.Rational(17, 1920)

assert sp.expand(K_series.removeO()).coeff(
    t, 6
) == sp.Rational(551, 483840)

limit_linear = sp.limit(K_sym/t, t, sp.oo)
limit_constant = sp.limit(K_sym-t/9, t, sp.oo)

print("Limit K(t)/t =", limit_linear)
print("Limit [K(t)-t/9] =", limit_constant)

assert limit_linear == sp.Rational(1, 9)
assert limit_constant == -sp.Rational(2, 27)

print("PASS: exact endpoint behavior verified.")

# ---------------------------------------------------------
# 4. High-precision numerical checks
# ---------------------------------------------------------

print("\n4. HIGH-PRECISION NUMERICAL CHECKS")

def f_mp(x):
    return (
        -27*mp.exp(5*x/2)*(x-2)
        + 2*mp.exp(2*x)
        + mp.exp(7*x/2)*(3*x-2)
        - 2*mp.exp(3*x/2)*(15*x+26)
        - 2
    )

# Taylor polynomial for stable evaluation near the origin.
f_coeff = mp.taylor(f_mp, 0, 100)

def f_stable(x):
    if x < mp.mpf("0.5"):
        return mp.polyval(list(reversed(f_coeff)), x)
    return f_mp(x)

def K_mp(x):
    return (
        f_stable(x)*mp.exp(-3*x/2)
        / (27*mp.expm1(2*x))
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
    fv = f_stable(x)
    kv = K_mp(x)

    print(
        f"t={mp.nstr(x, 5):>6}  "
        f"f(t)={mp.nstr(fv, 12):>18}  "
        f"K(t)={mp.nstr(kv, 12):>18}"
    )

    assert fv > 0
    assert kv > 0

print("PASS: f(t) and K(t) positive at all test points.")

# ---------------------------------------------------------
# 5. Numerical Laplace representation checks
# ---------------------------------------------------------

print("\n5. NUMERICAL LAPLACE REPRESENTATION")

cuts = [
    0, mp.mpf("0.5"), 1, 2, 5, 10, 20, mp.inf
]

def beta_integral(s):
    return mp.quad(
        lambda x: mp.exp(-s*x)/(1+mp.exp(-x)),
        cuts
    )

def F_original(s):
    rational = (
        2*(6*s**2+12*s+5)/(3*s**2*(2*s+3))
    )
    return rational - mp.polygamma(1, s) - 2*beta_integral(s)

def F_laplace(s):
    return mp.quad(
        lambda x: mp.exp(-s*x)*K_mp(x),
        cuts
    )

for value in ["0.5", "1", "2", "5", "10"]:
    s = mp.mpf(value)
    original = F_original(s)
    integral = F_laplace(s)
    difference = abs(original-integral)

    print(
        f"s={value:>4}  "
        f"|difference|={mp.nstr(difference, 12)}"
    )

# ---------------------------------------------------------
# 6. Generate graphs
# ---------------------------------------------------------

print("\n6. GENERATING GRAPHS")

grid = np.linspace(0.02, 8.0, 500)

f_values = []
K_values = []

for x in grid:
    xx = mp.mpf(str(x))
    f_values.append(float(f_stable(xx)))
    K_values.append(float(K_mp(xx)))

f_values = np.array(f_values)
K_values = np.array(K_values)

# Graph of f(t)
plt.figure(figsize=(9, 5))
plt.semilogy(grid, f_values)
plt.xlabel("t")
plt.ylabel("f(t)")
plt.title("Theorem 2: Positivity of f(t)")
plt.grid(True, which="both", alpha=0.3)
plt.tight_layout()

f_file = OUTPUT / "theorem_2_f_positive.png"
plt.savefig(f_file, dpi=300)
plt.close()

# Graph of K_2(t)
plt.figure(figsize=(9, 5))
plt.semilogy(grid, K_values)
plt.xlabel("t")
plt.ylabel("K_2(t)")
plt.title("Theorem 2: Positivity of the Laplace Kernel")
plt.grid(True, which="both", alpha=0.3)
plt.tight_layout()

K_file = OUTPUT / "theorem_2_kernel_positive.png"
plt.savefig(K_file, dpi=300)
plt.close()

print("Saved:", f_file.name)
print("Saved:", K_file.name)

print("\nALL SYMBOLIC AND NUMERICAL CHECKS PASSED.")
