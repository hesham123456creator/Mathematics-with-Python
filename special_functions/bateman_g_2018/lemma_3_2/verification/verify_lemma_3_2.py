
import sympy as sp
import mpmath as mp

# ============================================================
# Lemma 3.2 — Generalized Bateman G-function
# Symbolic and high-precision numerical verification
# ============================================================

h, t = sp.symbols("h t", positive=True)

# ------------------------------------------------------------
# 1. Analytical positivity inequality
#
# g(h,t) = 2(1-exp(-h*t)) - h(1-exp(-2*t)).
#
# For fixed t>0:
# g(0,t) = g(2,t) = 0
# d²g/dh² = -2*t²*exp(-h*t) < 0.
#
# Strict concavity implies g(h,t)>0 for 0<h<2.
# ------------------------------------------------------------

g = 2*(1 - sp.exp(-h*t)) - h*(1 - sp.exp(-2*t))

g0 = sp.simplify(g.subs(h, 0))
g2 = sp.simplify(g.subs(h, 2))
g_second = sp.simplify(sp.diff(g, h, 2))

print("1. Symbolic concavity verification")
print("g(0,t) =", g0)
print("g(2,t) =", g2)
print("d²g/dh² =", g_second)

assert g0 == 0
assert g2 == 0
assert sp.simplify(
    g_second + 2*t**2*sp.exp(-h*t)
) == 0

print("PASS: endpoint identities and strict concavity identity.")

# ------------------------------------------------------------
# 2. Verify the kernel inequality identity
# ------------------------------------------------------------

K = 2*(1 - sp.exp(-h*t))/(1 - sp.exp(-2*t))

identity = sp.simplify(
    K - h - g/(1 - sp.exp(-2*t))
)

assert identity == 0

print("\n2. Kernel inequality identity")
print("PASS: K(h,t)-h = g(h,t)/(1-exp(-2*t)).")

# ------------------------------------------------------------
# 3. High-precision numerical verification
# ------------------------------------------------------------

mp.mp.dps = 80

h_values = [
    mp.mpf("0.1"),
    mp.mpf("0.3"),
    mp.mpf("0.8"),
    mp.mpf("1.2"),
    mp.mpf("1.8"),
    mp.mpf("1.99"),
]

t_values = [
    mp.mpf("0.001"),
    mp.mpf("0.01"),
    mp.mpf("0.1"),
    mp.mpf("0.5"),
    mp.mpf("1"),
    mp.mpf("5"),
    mp.mpf("10"),
]

tests = 0

for hv in h_values:
    for tv in t_values:
        kernel = (
            2*(1 - mp.exp(-hv*tv))
            /(1 - mp.exp(-2*tv))
        )
        assert kernel > hv
        tests += 1

print("\n3. Basic inequality verification")
print(f"PASS: {tests} high-precision tests.")
print("Precision:", mp.mp.dps, "decimal digits.")

# ------------------------------------------------------------
# 4. Numerical verification for r=1, s<=h
# ------------------------------------------------------------

r1_tests = 0

for hv in h_values:
    for tv in t_values:
        for ratio in [
            mp.mpf("-1"),
            mp.mpf("0"),
            mp.mpf("0.5"),
            mp.mpf("1"),
        ]:
            sv = ratio*hv

            kernel = (
                2*(1 - mp.exp(-hv*tv))
                /(1 - mp.exp(-2*tv))
                - sv
            )

            assert kernel > 0
            r1_tests += 1

print("\n4. r=1 kernel verification")
print(f"PASS: {r1_tests} tests with s <= h.")

# ------------------------------------------------------------
# 5. Numerical verification for r>=2, s<0
# ------------------------------------------------------------

r_values = [2, 3, 4, 5, 6]

s_values = [
    mp.mpf("-0.1"),
    mp.mpf("-1"),
    mp.mpf("-5"),
]

higher_tests = 0

for hv in h_values:
    for tv in t_values:
        base = (
            2*(1 - mp.exp(-hv*tv))
            /(1 - mp.exp(-2*tv))
        )

        for rv in r_values:
            for sv in s_values:
                kernel = (
                    base
                    - sv*tv**(rv-1)
                    / mp.factorial(rv-1)
                )

                assert kernel > 0
                higher_tests += 1

print("\n5. r>=2 kernel verification")
print(f"PASS: {higher_tests} tests with s < 0.")

# ------------------------------------------------------------
# 6. Final report
# ------------------------------------------------------------

print("\n" + "="*55)
print("LEMMA 3.2 PRELIMINARY VERIFICATION: PASS")
print("="*55)
print("Analytical concavity identity: PASS")
print("Kernel identity: PASS")
print("Numerical tests support kernel positivity.")
print("Numerical tests do not replace analytical proof.")
