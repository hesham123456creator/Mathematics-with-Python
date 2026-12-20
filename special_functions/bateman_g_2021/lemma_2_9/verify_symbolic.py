import sympy as sp

x = sp.symbols("x", positive=True)
g = sp.symbols("g")

# Recurrence: G(x+1) = -G(x) + 2/x
g1 = -g + 2/x
g2 = -g1 + 2/(x + 1)
g3 = -g2 + 2/(x + 2)

def L(z, Gz, Gprime_z):
    return (
        -Gprime_z
        - 4*z*Gz**2
        + 8*Gz
        - (4*z + 1)/z**2
    )

# G'(x+1) = -G'(x) - 2/x^2
gp = sp.symbols("gp")
gp1 = -gp - 2/x**2

Lx = L(x, g, gp)
Lx1 = L(x + 1, g1, gp1)

L1_expected = (
    2*gp - 4*g1**2
    + (6*x**2 + 10*x + 3)/(x**2*(x + 1)**2)
)

print("CHECK 1: L(x+1)-L(x) = L1(x)")
print(sp.factor(Lx1 - Lx - L1_expected))

# Define L2 from the paper's displayed expression.
R = (
    4*x**5 + 34*x**4 + 98*x**3 + 99*x**2 + 3*x - 9
) / (4*x**2*(x + 1)*(x + 2)*(x + 3)**2)

L2 = 16/((x + 1)*(x + 2))*(g1 - R)

# Shift L2 by 2, using G(x+3) = g3.
y = x + 2
g1_shift = g3
R_shift = (
    4*y**5 + 34*y**4 + 98*y**3 + 99*y**2 + 3*y - 9
) / (4*y**2*(y + 1)*(y + 2)*(y + 3)**2)

L2_shift = 16/((y + 1)*(y + 2))*(g1_shift - R_shift)

difference = sp.factor(L2_shift - L2)

P = (
    8*x**8 + 176*x**7 + 1590*x**6 + 7562*x**5
    + 20037*x**4 + 28220*x**3 + 16471*x**2
    - 1020*x - 1800
)

corrected = (
    -32*(2*x + 5)*g1/((x + 1)*(x + 2)*(x + 3)*(x + 4))
    + 8*P/(
        x**2*(x + 1)**2*(x + 2)**2
        *(x + 3)**2*(x + 4)**2*(x + 5)**2
    )
)

print("\nCHECK 2: corrected third difference")
print(sp.factor(difference - corrected))

T = P / (
    4*x**2*(x + 1)*(x + 2)*(x + 3)
    *(x + 4)*(x + 5)**2*(2*x + 5)
)

lower_bound = 1/(x + 1) + 1/(2*(x + 1)**2)

margin_expected = (
    2*x**6 + 39*x**5 + 293*x**4 + 1209*x**3
    + 2549*x**2 + 2820*x + 1800
) / (
    4*x**2*(x + 1)**2*(x + 2)*(x + 3)
    *(x + 4)*(x + 5)**2*(2*x + 5)
)

print("\nCHECK 3: analytical positivity margin")
print(sp.factor(lower_bound - T - margin_expected))

print("\nAll three checks should be exactly 0.")
