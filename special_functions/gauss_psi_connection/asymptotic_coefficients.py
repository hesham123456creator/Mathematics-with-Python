
import sympy as sp

# --------------------------------------------------
# Direct symbolic derivation of asymptotic coefficients
# --------------------------------------------------

z, j, k = sp.symbols("z j k", positive=True)
MAX_ORDER = 7

print("=" * 75)
print("DIRECT SYMBOLIC DERIVATION OF ASYMPTOTIC COEFFICIENTS")
print("=" * 75)

# Geometric moments:
# M_r(z) = sum(j**r * z**j, j=0,...,infinity)

M = [1 / (1-z)]

for r in range(1, MAX_ORDER + 3):
    M.append(sp.factor(z * sp.diff(M[-1], z)))

# Inner power sums:
# S_c(j) = sum((k-1)*k**c, k=1,...,j)

S = []

for c in range(MAX_ORDER + 1):
    Sc = sp.summation(
        (k-1)*k**c,
        (k, 1, j)
    )
    S.append(sp.factor(Sc))

# Derive each coefficient of x = 1/m.
#
# 1/(1+x)
# 1/(1+(j+2)x)
# sum((k-1)/(1+k*x))

print("\nDERIVED ASYMPTOTIC COEFFICIENTS")
print("-" * 75)

q = []

for n in range(MAX_ORDER + 1):

    P = 0

    for a in range(n + 1):
        for b in range(n - a + 1):

            c = n - a - b

            P += (
                (-1)**n
                * (j+2)**b
                * S[c]
            )

    P = sp.Poly(sp.expand(P), j)

    # Sum polynomial moments over j
    total = 0

    for (r,), coefficient in P.terms():
        total += coefficient * M[r]

    qn = sp.factor(
        (1-z)**3 / z**2 * total
    )

    q.append(qn)

    print(f"\nCoefficient of x^{n}:")
    sp.pprint(qn)

print("\nSYMBOLIC DERIVATION COMPLETED")

# --------------------------------------------------
# Automatic coefficient verification
# --------------------------------------------------

expected = [
    1,
    -(7 - 2*z)/(1-z),
    (3*z**2 - 12*z + 35)/(1-z)**2,

    (4*z**3 - 23*z**2 + 20*z - 155)/(1-z)**3,

    (5*z**4 - 32*z**3 + 154*z**2
     + 266*z + 651)/(1-z)**4,

    (6*z**5 - 47*z**4 + 28*z**3
     - 1778*z**2 - 3570*z - 2667)/(1-z)**5,

    (7*z**6 - 60*z**5 + 489*z**4
     + 4516*z**3 + 23829*z**2
     + 29688*z + 10795)/(1-z)**6,

    (8*z**7 - 79*z**6 - 168*z**5
     - 17293*z**4 - 118648*z**3
     - 277401*z**2 - 206680*z - 43435)/(1-z)**7
]

print("\nAUTOMATIC SYMBOLIC VERIFICATION")
print("=" * 75)

for n in range(MAX_ORDER + 1):

    difference = sp.factor(q[n] - expected[n])

    print(
        f"Order {n}:",
        "PASS" if difference == 0 else "FAIL"
    )
