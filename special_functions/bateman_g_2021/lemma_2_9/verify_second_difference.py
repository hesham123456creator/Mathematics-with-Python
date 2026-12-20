import sympy as sp

x, g, gp = sp.symbols("x g gp", positive=True)

# Recurrence and its derivative
g1 = -g + 2/x
g2 = -g1 + 2/(x + 1)
g3 = -g2 + 2/(x + 2)

gp2 = gp + 2/x**2 - 2/(x + 1)**2

def L1(z, Gprime, Gnext):
    return (
        2*Gprime - 4*Gnext**2
        + (6*z**2 + 10*z + 3)/(z**2*(z + 1)**2)
    )

L1_x = L1(x, gp, g1)
L1_x2 = L1(x + 2, gp2, g3)

R = (
    4*x**5 + 34*x**4 + 98*x**3 + 99*x**2 + 3*x - 9
) / (4*x**2*(x + 1)*(x + 2)*(x + 3)**2)

L2 = 16/((x + 1)*(x + 2))*(g1 - R)

difference = sp.factor(L1_x2 - L1_x - L2)

print("CHECK: L1(x+2)-L1(x)-L2(x)")
print(difference)
print("PASS" if difference == 0 else "FAIL")
