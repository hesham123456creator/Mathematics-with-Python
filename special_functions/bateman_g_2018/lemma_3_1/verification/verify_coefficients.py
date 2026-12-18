import sympy as sp

h, z = sp.symbols("h z")
N = 10

# Verify the Bernoulli generating-function identity.
lhs = (z * sp.exp(h*z/2) - z) / (sp.exp(z) - 1)

rhs = sum(
    (sp.bernoulli(n, h/2) - sp.bernoulli(n, 0))
    * z**n / sp.factorial(n)
    for n in range(1, N + 1)
)

difference = sp.simplify(
    sp.series(lhs - rhs, z, 0, N + 1).removeO()
)

print("Generating-function verification:",
      "PASS" if difference == 0 else "FAIL")

# Verify equivalence of equations (22) and (23).
all_pass = difference == 0

for n in range(1, N + 1):
    coeff_22 = (
        (-1)**(n + 1) * sp.Rational(2**n, n)
        * (sp.bernoulli(n, h/2) - sp.bernoulli(n, 0))
    )

    coeff_23 = (
        (-1)**(n + 1) * sp.Rational(1, n)
        * sum(
            sp.binomial(n, r) * 2**r
            * sp.bernoulli(r, 0) * h**(n-r)
            for r in range(n)
        )
    )

    passed = sp.simplify(coeff_22 - coeff_23) == 0
    all_pass = all_pass and passed
    print(f"n={n:2d}: {'PASS' if passed else 'FAIL'}")

print("\nFINAL RESULT:", "PASS" if all_pass else "FAIL")
