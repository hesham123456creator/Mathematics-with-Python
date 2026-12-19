#!/usr/bin/env python3
"""Symbolic and numerical checks for Hegazy et al. (2019), Lemma 4.1.

This script verifies the coefficients C_2,...,C_6 printed in the paper's
expansion of chi_n - chi_{n+2}, and checks their values at the proposed
parameters. It also checks the leading asymptotic constants numerically.

The coefficient formulas are transcribed from the paper (p. 128); the
numerical checks are corroborative and do not replace the paper's proof.
"""
import mpmath as mp
import sympy as sp

a, b, r, s = sp.symbols("alpha beta rho sigma", real=True)

C2 = 2 - a
C3 = -2 * (5 + b) + a * (2 + a + 2*r)
C4 = 38 - a**3 - 3*a**2*(1+r) + 3*b*(2+r) + a*(-4 + 3*b - 3*r*(2+r) + 3*s)
C5 = (
    a**4 + 4*a**3*(1+r)
    + 2*(-65 + b**2 - 2*b*(4+r*(3+r)-s))
    + a**2*(8-4*b+6*r*(2+r)-4*s)
    + 4*a*(2-b*(3+2*r)+r*(4+r*(3+r)-2*s)-3*s)
)
C6 = (
    422 - a**5 - 5*a**4*(1+r)
    + 5*b*(2+r)*(4-b+r*(2+r)-2*s)
    + sp.Rational(5,3)*a**3*(-8+3*b-6*r*(2+r)+3*s)
    + 5*a**2*(b*(4+3*r)-2*(1+r)*(2+r*(2+r))+(4+3*r)*s)
    - a*(16+5*b**2-5*b*(8+r*(8+3*r)-2*s)-40*s
         + 5*(r*(2+r)*(4+r*(2+r))-r*(8+3*r)*s+s**2))
)

target = {a: 2, b: 3, r: 2, s: sp.Rational(4, 3)}
coeffs = [C2, C3, C4, C5, C6]
values = [sp.simplify(c.subs(target)) for c in coeffs]
expected = [0, 0, 0, 0, sp.Rational(32, 9)]

print("SYMBOLIC COEFFICIENT CHECK")
for i, (value, exp) in enumerate(zip(values, expected), start=2):
    status = "PASS" if value == exp else "FAIL"
    print(f"C{i} = {value}; expected {exp}: {status}")

if values != expected:
    raise SystemExit("Coefficient verification failed.")

# Verify the leading error constant using high-precision evaluations.
mp.mp.dps = 80
def G(x):
    return mp.digamma((x + 1)/2) - mp.digamma(x/2)

def A(x):
    return mp.mpf('0.5') * mp.log(
        1 + (2*x + 3)/(x*x + 2*x + mp.mpf(4)/3)
    ) + 2/(x*(x+1))

print("\nNUMERICAL LEADING-ERROR CHECK")
for n in (100, 300, 1000, 3000, 10000):
    x = mp.mpf(n)
    chi = G(x) - A(x)
    scaled = x**5 * chi
    diff_scaled = x**6 * (chi - (G(x+2) - A(x+2)))
    print(f"n={n:5d}  n^5*chi_n={mp.nstr(scaled, 18)}"
          f"  n^6*(chi_n-chi_(n+2))={mp.nstr(diff_scaled, 18)}")

print("\nExpected limits:")
print("n^5 * chi_n -> 16/45 =", mp.nstr(mp.mpf(16)/45, 18))
print("n^6 * (chi_n-chi_(n+2)) -> 32/9 =", mp.nstr(mp.mpf(32)/9, 18))
print("\nPASS: symbolic coefficient substitution completed.")
