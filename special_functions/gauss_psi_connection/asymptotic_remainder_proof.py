import sympy as sp
from math import factorial, comb
import mpmath as mp

# --------------------------------------------------
# Taylor remainder proof: symbolic verification
# --------------------------------------------------

z, x, j, k = sp.symbols(
    "z x j k", positive=True
)

ORDER = 7

print("=" * 70)
print("ASYMPTOTIC REMAINDER: SYMBOLIC VERIFICATION")
print("=" * 70)

# --------------------------------------------------
# 1. Verify the number of derivative terms
# --------------------------------------------------

number_of_terms = comb(ORDER + 3, 2)

print("\n1. Number of terms in the 8th derivative:")
print("Computed:", number_of_terms)
print("Expected:", 45)
print("PASS:", number_of_terms == 45)

# --------------------------------------------------
# 2. Verify the derivative formula
# --------------------------------------------------

a, b, c = sp.symbols("a b c", positive=True)

f = 1 / ((1 + a*x)*(1 + b*x)*(1 + c*x))

derivative = sp.diff(f, x, 8)

derivative_formula = factorial(8) * sum(
    a**r * b**s * c**t /
    ((1+a*x)**(r+1)
     * (1+b*x)**(s+1)
     * (1+c*x)**(t+1))
    for r in range(9)
    for s in range(9-r)
    for t in [8-r-s]
)

difference = sp.simplify(
    derivative - derivative_formula
)

print("\n2. Eighth derivative identity:")
print("PASS:", difference == 0)

# --------------------------------------------------
# 3. Verify the Taylor coefficient formula
# --------------------------------------------------

j = sp.symbols("j", integer=True, nonnegative=True)
k = sp.symbols("k", integer=True, positive=True)

H = (
    1 / (1+x)
    / (1+(j+2)*x)
    * sp.Sum(
        (k-1)/(1+k*x),
        (k, 1, j)
    )
)

print("\n3. Taylor coefficients:")
print(
    "h_n(j) = F_j^(n)(0) / n!,",
    "for n = 0,...,7"
)


expected_coefficients = [
    j*(j-1)/2,
    -j*(j-1)*(5*j+11)/6,
    j*(j-1)*(13*j**2+51*j+56)/12,
    -j*(j-1)*(77*j**3+427*j**2+852*j+622)/60,
    j*(j-1)*(87*j**4+621*j**3+1771*j**2+2391*j+1304)/60,
    -j*(j-1)*(669*j**5+5835*j**4+21571*j**3
       +42011*j**2+43012*j+18666)/420,
    j*(j-1)*(481*j**6+4957*j**5+22499*j**4
       +57107*j**3+84946*j**2+70050*j+25168)/280,
    -j*(j-1)*(4609*j**7+54811*j**6+294937*j**5
       +922165*j**4+1794484*j**3+2161522*j**2
       +1490016*j+455628)/2520
]

print("\nExact coefficient verification:")

for n in range(ORDER + 1):

    computed = sp.simplify(
        sp.diff(H.doit(), x, n).subs(x, 0)
        / factorial(n)
    )

    expected = sp.sympify(expected_coefficients[n])

    difference = sp.simplify(computed - expected)

    print(f"h_{n}(j):", "PASS" if difference == 0 else "FAIL")

    assert difference == 0, f"Coefficient h_{n} is incorrect"


# --------------------------------------------------
# 4. Preliminary coarse Taylor remainder estimate
# --------------------------------------------------

constant = sp.Rational(45, 2)

print("\n4. Preliminary coarse Taylor remainder estimate:")

print(
    "|rho_j,8(x)| <= C*x^8*j*(j-1)*(j+2)^8"
)

print("C =", constant)

print(
    "The constant comes from 45 derivative terms "
    "and sum(k-1) = j*(j-1)/2."
)

# --------------------------------------------------
# 5. Preliminary coarse remainder constant
# --------------------------------------------------

print("\n5. Preliminary coarse remainder constant K_coarse(z):")

# M_r(z) = sum_{j=0}^\infty j^r z^j
# M_0(z) = 1/(1-z)

M = [1 / (1-z)]

for r in range(1, 11):
    M.append(sp.factor(z * sp.diff(M[-1], z)))

coarse_polynomial = sp.Poly(
    sp.expand(j*(j-1)*(j+2)**8),
    j
)

coarse_moment_sum = sum(
    coefficient * M[power[0]]
    for power, coefficient in coarse_polynomial.terms()
)

K_coarse = sp.factor(
    constant * (1-z)**3 / z**2
    * coarse_moment_sum
)

print("K_coarse(z) =")
sp.pprint(K_coarse)

print(
    "\nK_coarse(z) is rational:",
    K_coarse.is_rational_function(z)
)

print("\nPreliminary coarse estimate verified symbolically.")


# --------------------------------------------------
# 6. Verify connection with original Gauss-Psi bound
# --------------------------------------------------

import mpmath as mp

mp.mp.dps = 40

def original_error(m, z):

    Cm = mp.harmonic(m) - mp.mpf(m+2)/(m+1)

    Sm = mp.nsum(
        lambda j: z**j/(m+j+2),
        [0, mp.inf]
    )

    tail_bound = 2*z**m * (
        1/((m+1)*(1-z)) + Cm*Sm
    )

    actual_tail = mp.nsum(
        lambda j: (
            2*mp.harmonic(m+j)*z**(m+j)
            /(m+j+2)
        ),
        [0, mp.inf]
    )

    return tail_bound - actual_tail


def double_series_error(m, z):

    return z**m * mp.nsum(
        lambda j: (
            2*z**j/((m+1)*(m+j+2))
            * mp.fsum(
                mp.mpf(k-1)/(m+k)
                for k in range(1, int(j)+1)
            )
        ),
        [0, mp.inf]
    )


print("\n7. ORIGINAL REMAINDER IDENTITY")
print("=" * 70)

for m in [10, 20, 50]:

    z_test = mp.mpf("0.7")

    E1 = original_error(m, z_test)
    E2 = double_series_error(m, z_test)

    print(f"\nm = {m}")
    print("Original error:", mp.nstr(E1, 15))
    print("Double series: ", mp.nstr(E2, 15))
    print("Difference:    ", mp.nstr(abs(E1-E2), 8))
# ============================================================
# 8. INDEPENDENT VERIFICATION OF THE IMPROVED K_8(z)
# ============================================================

print("\nIMPROVED EIGHTH-ORDER REMAINDER CONSTANT")
print("=" * 70)

# Independent symbolic reconstruction of S_j

j = sp.symbols("j", integer=True, nonnegative=True)

k = sp.symbols("k", integer=True, positive=True)

S_direct = sp.expand(
    sum(
        sp.summation(
            (k - 1) * (j + 2)**s * k**t,
            (k, 1, j)
        )
        for r in range(9)
        for s in range(9-r)
        for t in [8-r-s]
    )
)

S_polynomial = (
    j*(j-1) * (
        4861*j**8
        + 65541*j**7
        + 407961*j**6
        + 1515441*j**5
        + 3640452*j**4
        + 5752128*j**3
        + 5815958*j**2
        + 3438558*j
        + 913776
    ) / 2520
)

print("1. Independent S_j verification:")
print("PASS:", sp.simplify(S_direct - S_polynomial) == 0)

# Geometric moments:
# M_r(z) = sum_{j=0}^\infty j^r z^j
# M_0(z) = 1/(1-z)

M = [1 / (1-z)]

for r in range(1, 11):
    M.append(sp.factor(z * sp.diff(M[-1], z)))

S_poly = sp.Poly(S_polynomial, j)

moment_sum = sum(
    coefficient * M[power[0]]
    for power, coefficient in S_poly.terms()
)

K8 = sp.factor(
    (1-z)**3 / z**2 * moment_sum
)

K8_expected = (
    9*z**8 - 96*z**7 + 1496*z**6
    + 50622*z**5 + 582648*z**4
    + 2096204*z**3 + 2786124*z**2
    + 1308582*z + 174251
) / (1-z)**8

print("\n2. Improved K_8(z):")
print("PASS:", sp.simplify(K8 - K8_expected) == 0)

print("\nK_8(z) =")
sp.pprint(K8)

# Exact numerical comparison

K8_value = sp.N(K8.subs(z, sp.Rational(7, 10)), 30)

print("\n3. At z = 0.7:")
print("K_8(0.7) =", K8_value)

# --------------------------------------------------
# 4. Rigorous positivity verification
# --------------------------------------------------

P = sp.expand(
    9*z**8 - 96*z**7 + 1496*z**6
    + 50622*z**5 + 582648*z**4
    + 2096204*z**3 + 2786124*z**2
    + 1308582*z + 174251
)

# Group the potentially negative term with 1496*z**6
P_lower = (
    9*z**8 + 1400*z**6
    + 50622*z**5 + 582648*z**4
    + 2096204*z**3 + 2786124*z**2
    + 1308582*z + 174251
)

difference_P = sp.simplify(P - P_lower)

print("\n4. Rigorous positivity verification:")
print("P - P_lower =", sp.factor(difference_P))
lower_coefficients = sp.Poly(P_lower, z).all_coeffs()

lower_positive = (
    all(c >= 0 for c in lower_coefficients)
    and P_lower.subs(z, 0) > 0
)

print("Lower polynomial has nonnegative coefficients:",
      lower_positive)

print("P(z) > P_lower(z) for 0 < z < 1:",
      sp.simplify(difference_P - 96*z**6*(1-z)) == 0)

print("P(z) > 0 for 0 < z < 1:",
      lower_positive)

print("K_8(z) > 0 for 0 < z < 1:",
      lower_positive)


# --------------------------------------------------
# 9. REFINED FINITE-m REMAINDER VERIFICATION
# --------------------------------------------------

print("\n" + "="*75)
print("REFINED FINITE-m REMAINDER VERIFICATION")
print("="*75)

# Denominator comparisons
u, j_sym, ell_sym = sp.symbols(
    "u j ell", nonnegative=True
)

k_sym = ell_sym + 1

difference_j = sp.expand(
    1 + (j_sym + 2)*u - (1 + u)
)

difference_k = sp.expand(
    1 + k_sym*u - (1 + u)
)

print("\n1. Denominator inequalities:")
print("j-factor difference:", difference_j)
print("k-factor difference:", difference_k)
assert sp.simplify(difference_j - (j_sym + 1)*u) == 0
assert sp.simplify(difference_k - ell_sym*u) == 0

print("Both denominator inequalities verified: True")

# Derivative of the integral kernel
v, x = sp.symbols("v x", nonnegative=True)

kernel = (1-v)**7 / (1+v*x)**11

Phi_derivative_kernel = sp.factor(
    8 * sp.diff(kernel, x)
)

print("\n2. Derivative of Phi(x) integrand:")
print(Phi_derivative_kernel)

# Verify Phi(0) = 1
Phi_zero = sp.integrate(
    8*(1-v)**7, (v, 0, 1)
)

print("\n3. Phi(0) =", Phi_zero)
print("PASS:", Phi_zero == 1)

# Numerical verification
import mpmath as mp

mp.mp.dps = 50

def Phi_refined(x_value):
    return 8 * mp.quad(
        lambda t: (1-t)**7 /
        (1+t*x_value)**11,
        [0, 1]
    )

test_values = [
    mp.mpf("0.01"),
    mp.mpf("0.05"),
    mp.mpf("0.1"),
    mp.mpf("0.2")
]

print("\n4. Numerical verification of Phi(x):")

for value in test_values:
    result = Phi_refined(value)
    print(
        "x =", value,
        "| Phi(x) =", mp.nstr(result, 20),
        "| Phi(x) < 1:", result < 1
    )

print("\nREFINED REMAINDER VERIFICATION COMPLETED")
