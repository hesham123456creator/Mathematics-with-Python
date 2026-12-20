import sympy as sp

x = sp.symbols("x", positive=True)
g = sp.symbols("g")

# G(x) expansion from the paper's asymptotic formula.
G = (
    1/x + 1/(2*x**2) - 1/(4*x**4)
    + 1/(2*x**6) - 17/(8*x**8)
    + 31/(2*x**10)
)

Gp = sp.diff(G, x)

def L(z, Gz, Gpz):
    return -Gpz - 4*z*Gz**2 + 8*Gz - (4*z + 1)/z**2

def L1(z, Gpz, Gnext):
    return (
        2*Gpz - 4*Gnext**2
        + (6*z**2 + 10*z + 3)/(z**2*(z + 1)**2)
    )

def R(z):
    return (
        4*z**5 + 34*z**4 + 98*z**3 + 99*z**2 + 3*z - 9
    ) / (4*z**2*(z + 1)*(z + 2)*(z + 3)**2)

L2_expr = 16/((x + 1)*(x + 2))*(G.subs(x, x) - 2/x - R(x))
# G(x+1) is approximated by the shifted asymptotic expansion.
G1 = sp.series(G.subs(x, x + 1), x, sp.oo, 12).removeO()
L2_expr = 16/((x + 1)*(x + 2))*(G1 - R(x))

L_expr = L(x, G, Gp)
L1_expr = L1(x, Gp, G1)

for name, expr in [
    ("L2", L2_expr),
    ("L1", L1_expr),
    ("L", L_expr),
]:
    print(f"\n{name}:")
    print(sp.collect(sp.series(expr, x, sp.oo, 12).removeO().expand(), x))
