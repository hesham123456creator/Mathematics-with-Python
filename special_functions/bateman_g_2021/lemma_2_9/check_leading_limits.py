import sympy as sp

x = sp.symbols("x", positive=True)

G = (
    1/x + 1/(2*x**2) - 1/(4*x**4)
    + 1/(2*x**6) - 17/(8*x**8) + 31/(2*x**10)
)
Gp = sp.diff(G, x)

G1 = sp.series(
    G.subs(x, x + 1), x, sp.oo, 12
).removeO()

R = (
    4*x**5 + 34*x**4 + 98*x**3 + 99*x**2 + 3*x - 9
) / (4*x**2*(x + 1)*(x + 2)*(x + 3)**2)

L2 = 16/((x + 1)*(x + 2)) * (G1 - R)

L1 = (
    2*Gp - 4*G1**2
    + (6*x**2 + 10*x + 3)/(x**2*(x + 1)**2)
)

L = (
    -Gp - 4*x*G**2 + 8*G - (4*x + 1)/x**2
)

for name, expr, power, expected in [
    ("L2", L2, 9, sp.Rational(84)),
    ("L1", L1, 8, -sp.Rational(21, 4)),
    ("L", L, 7, sp.Rational(3, 4)),
]:
    coefficient = sp.limit(x**power * expr, x, sp.oo)
    print(f"{name}: x^{power} * {name}(x) -> {coefficient}")
    print("PASS" if coefficient == expected else "FAIL")
