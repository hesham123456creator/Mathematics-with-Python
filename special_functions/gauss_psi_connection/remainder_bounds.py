import mpmath as mp
mp.mp.dps = 50
import matplotlib.pyplot as plt
import os

# --------------------------------------------------
# Rigorous bounds for the Gauss-Psi remainder
#
# R_N(z) = sum_{n=N+1}^\infty a_n z^n
# a_n = 2 H_n / (n+2)
#
# L_p(N,z) < R_N(z) < U_p(N,z)
# --------------------------------------------------

mp.mp.dps = 100

os.makedirs("images", exist_ok=True)


def coefficient(n):
    """Compute a_n = 2 H_n / (n+2)."""
    return 2 * mp.harmonic(n) / (n + 2)


def exact_function(z):
    """Closed-form representation of D(z)."""
    return (2 / z**2) * (
        -z
        + mp.log(1 - z)**2 / 2
        - (1 - z) * mp.log(1 - z)
    )


def partial_sum(N, z):
    """Compute the first N terms of D(z)."""
    return mp.fsum(
        coefficient(n) * z**n
        for n in range(1, N + 1)
    )


def actual_remainder(N, z):
    """High-precision evaluation of R_N(z)."""
    return exact_function(z) - partial_sum(N, z)


def lower_bound(N, z, p):
    """Lower bound L_p(N,z)."""
    return mp.fsum(
        coefficient(N + 1 + k) * z**(N + 1 + k)
        for k in range(p)
    )


def upper_bound(N, z, p):
    """Upper bound U_p(N,z)."""
    L = lower_bound(N, z, p)

    return (
        L
        + coefficient(N + p + 1)
        * z**(N + p + 1) / (1 - z)
    )


# --------------------------------------------------
# Numerical verification
# --------------------------------------------------

print("\nGAUSS-PSI REMAINDER BOUNDS")
print("=" * 75)

N_values = [10, 50, 100]
z_values = [0.3, 0.5, 0.7, 0.9]
p_values = [1, 2, 5, 10, 20]

for z in z_values:
    print(f"\n z = {z}")

    for N in N_values:
        R = actual_remainder(N, mp.mpf(str(z)))

        print(f"\n N = {N}")
        print(f"Actual remainder = {mp.nstr(R, 12)}")

        for p in p_values:
            L = lower_bound(N, mp.mpf(str(z)), p)
            U = upper_bound(N, mp.mpf(str(z)), p)

            verified = L < R < U

            width = U - L

            print(
                f"p={p:2d} | "
                f"L={mp.nstr(L, 8):>14} | "
                f"U={mp.nstr(U, 8):>14} | "
                f"Width={mp.nstr(width, 5):>12} | "
                f"Verified={verified}"
            )


# --------------------------------------------------
# Plot: Enclosure width versus p
# --------------------------------------------------

N = 50
z = mp.mpf("0.7")

p_plot = list(range(1, 31))
widths = [
    float(upper_bound(N, z, p) - lower_bound(N, z, p))
    for p in p_plot
]

plt.figure(figsize=(9, 6))

plt.semilogy(p_plot, widths, marker="o")

plt.xlabel("Number of retained terms p")
plt.ylabel("Width of the enclosure")
plt.title("Convergence of Gauss-Psi Remainder Bounds")

plt.grid(True, which="both", linestyle="--", alpha=0.6)
plt.tight_layout()

plt.savefig(
    "images/gauss_psi_remainder_bounds.png",
    dpi=300
)

plt.show()

print("\nPlot saved successfully!")

# --------------------------------------------------
# Sharpness study: relative errors of the bounds
# --------------------------------------------------

N = 50
z = mp.mpf("0.7")

p_values = list(range(1, 31))

R = actual_remainder(N, z)

lower_errors = []
upper_errors = []

print("\nSHARPNESS STUDY")
print("=" * 65)
print(f"N = {N}, z = {z}")
print(f"Actual remainder = {mp.nstr(R, 12)}")

for p in p_values:
    L = lower_bound(N, z, p)
    U = upper_bound(N, z, p)

    error_L = (R - L) / R
    error_U = (U - R) / R

    lower_errors.append(float(error_L))
    upper_errors.append(float(error_U))

    if p in [1, 2, 5, 10, 20, 30]:
        print(
            f"p = {p:2d} | "
            f"Lower relative error = {mp.nstr(error_L, 8)} | "
            f"Upper relative error = {mp.nstr(error_U, 8)}"
        )

plt.figure(figsize=(9, 6))

plt.semilogy(
    p_values, lower_errors,
    marker="o", label="Lower bound error"
)

plt.semilogy(
    p_values, upper_errors,
    marker="s", label="Upper bound error"
)

plt.xlabel("Number of retained terms p")
plt.ylabel("Relative error")
plt.title("Sharpness of Gauss-Psi Remainder Bounds")

plt.legend()
plt.grid(True, which="both", linestyle="--", alpha=0.6)
plt.tight_layout()

plt.savefig(
    "images/gauss_psi_bound_sharpness.png",
    dpi=300
)

plt.show()

print("\nSharpness study completed successfully!")

# --------------------------------------------------
# Sharper harmonic-number upper bound
# --------------------------------------------------

def sharper_upper_bound(N, z, p):
    """
    Sharper upper bound for the Gauss-Psi remainder.

    Uses an estimate involving harmonic numbers.
    """

    m = N + p + 1

    Hm = mp.harmonic(m)

    Cm = Hm - mp.mpf(m + 2) / (m + 1)

    Sm = (
        -mp.log(1 - z)
        - sum(z**k / k for k in range(1, m + 2))
    ) / z**(m + 2)

    L = lower_bound(N, z, p)

    tail_bound = z**m * (
        2 / ((m + 1) * (1 - z))
        + 2 * Cm * Sm
    )

    return L + tail_bound

# --------------------------------------------------
# Comparison: original and sharper upper bounds
# --------------------------------------------------

print("\nCOMPARISON OF UPPER BOUNDS")
print("=" * 75)

test_cases = [
    (10, mp.mpf("0.5"), 5),
    (50, mp.mpf("0.7"), 10),
    (100, mp.mpf("0.9"), 20),
]

for N, z, p in test_cases:

    R = actual_remainder(N, z)

    U_original = upper_bound(N, z, p)
    U_sharper = sharper_upper_bound(N, z, p)

    print(f"\nN = {N}, z = {z}, p = {p}")
    print(f"Actual remainder:  {mp.nstr(R, 12)}")
    print(f"Original upper:    {mp.nstr(U_original, 12)}")
    print(f"Sharper upper:     {mp.nstr(U_sharper, 12)}")

    print(
        "Sharper bound is valid:",
        U_sharper > R
    )

    print(
        "Sharper than original:",
        U_sharper < U_original
    )
# --------------------------------------------------
# Systematic verification of the sharper upper bound
# --------------------------------------------------

print("\nSYSTEMATIC VERIFICATION OF THE NEW THEOREM")
print("=" * 75)

test_N = [1, 5, 10, 50, 100]
test_p = [1, 2, 5, 10, 20]
test_z = [
    mp.mpf("0.2"),
    mp.mpf("0.5"),
    mp.mpf("0.7"),
    mp.mpf("0.9"),
    mp.mpf("0.99")
]

total_tests = 0
passed_tests = 0

for N in test_N:
    for p in test_p:
        for z in test_z:

            R = actual_remainder(N, z)
            L = lower_bound(N, z, p)
            U_new = sharper_upper_bound(N, z, p)
            U_old = upper_bound(N, z, p)

            valid = (
                L < R < U_new < U_old
            )

            total_tests += 1

            if valid:
                passed_tests += 1

print(f"Total tests: {total_tests}")
print(f"Passed tests: {passed_tests}")
print(f"Failed tests: {total_tests - passed_tests}")

if passed_tests == total_tests:
    print("\nALL TESTS PASSED!")
else:
    print("\nSOME TESTS FAILED!")

# --------------------------------------------------
# Asymptotic behavior of the new upper-bound error
# --------------------------------------------------

print("\nASYMPTOTIC VERIFICATION")
print("=" * 75)

mp.mp.dps = 300

z = mp.mpf("0.7")
N = 10

m_values = [100, 200, 300, 500, 700, 1000]

print(f"Fixed parameters: N = {N}, z = {z}")
print("\n")
print(f"{'m':>6} {'p':>6} {'Q_m(z)':>25} {'|Q_m-1|':>20}")

for m in m_values:

    p = m - N - 1

    R = actual_remainder(N, z)
    U_new = sharper_upper_bound(N, z, p)

    E = U_new - R

    Q = (
        m**3 * (1 - z)**3 * E
        / (2 * z**(m + 2))
    )

    print(
        f"{m:6d} {p:6d} "
        f"{mp.nstr(Q, 16):>25} "
        f"{mp.nstr(abs(Q - 1), 10):>20}"
    )

print("\nAsymptotic verification completed!")

# --------------------------------------------------
# Second-order asymptotic verification
# --------------------------------------------------

print("\nSECOND-ORDER ASYMPTOTIC VERIFICATION")
print("=" * 75)

z = mp.mpf("0.7")

A_exact = (7 - 2 * z) / (1 - z)

print(f"Fixed z = {z}")
print(f"Theoretical A(z) = {mp.nstr(A_exact, 16)}")
print()

print(f"{'m':>8} {'m(1-Q_m)':>22} {'Absolute error':>22}")

for m in [100, 200, 300, 500, 700, 1000]:

    p = m - N - 1

    R = actual_remainder(N, z)
    U_new = sharper_upper_bound(N, z, p)

    E = U_new - R

    Q = (
        m**3 * (1 - z)**3 * E
        / (2 * z**(m + 2))
    )

    A_m = m * (1 - Q)

    error = abs(A_m - A_exact)

    print(
        f"{m:8d} "
        f"{mp.nstr(A_m, 14):>22} "
        f"{mp.nstr(error, 12):>22}"
    )

print("\nSecond-order verification completed!")

# --------------------------------------------------
# Third-order asymptotic verification
# --------------------------------------------------

print("\nTHIRD-ORDER ASYMPTOTIC VERIFICATION")
print("=" * 75)

z = mp.mpf("0.7")

A_exact = (7 - 2 * z) / (1 - z)

B_exact = (
    3 * z**2 - 12 * z + 35
) / (1 - z)**2

C_exact = (
    4 * z**3 - 23 * z**2 + 20 * z - 155
) / (1 - z)**3

D_exact = (
    5 * z**4 - 32 * z**3
    + 154 * z**2 + 266 * z + 651
) / (1 - z)**4

print(f"D(z) = {mp.nstr(D_exact, 14)}")
print(f"C(z) = {mp.nstr(C_exact, 14)}")
print(f"Fixed z = {z}")
print(f"Theoretical A(z) = {mp.nstr(A_exact, 16)}")
print(f"Theoretical B(z) = {mp.nstr(B_exact, 16)}")
print()

print(
    f"{'m':>8} {'B_m(z)':>22} "
    f"{'Absolute error':>22}"
)

for m in [100, 200, 300, 500, 700, 1000]:

    p = m - N - 1

    R = actual_remainder(N, z)
    U_new = sharper_upper_bound(N, z, p)

    E = U_new - R

    Q = (
        m**3 * (1 - z)**3 * E
        / (2 * z**(m + 2))
    )

    B_m = m**2 * (
        Q - 1 + A_exact / m
    )

    error = abs(B_m - B_exact)

    print(
        f"{m:8d} "
        f"{mp.nstr(B_m, 14):>22} "
        f"{mp.nstr(error, 12):>22}"
    )

print("\nThird-order verification completed!")


# --------------------------------------------------
# Third-order residual diagnostic
# --------------------------------------------------

print("\nTHIRD-ORDER RESIDUAL DIAGNOSTIC")
print("=" * 75)

z = mp.mpf("0.7")

A_exact = (7 - 2 * z) / (1 - z)

B_exact = (
    3 * z**2 - 12 * z + 35
) / (1 - z)**2

C_exact = (
    4 * z**3 - 23 * z**2 + 20 * z - 155
) / (1 - z)**3

print(f"C(z) = {mp.nstr(C_exact, 14)}")
print(f"Fixed z = {z}")
print(f"A(z) = {mp.nstr(A_exact, 14)}")
print(f"B(z) = {mp.nstr(B_exact, 14)}")
print()

print(f"{'m':>8} {'m^2*(T-C)-mD':>25}")

for m in [1000, 1500, 2000, 3000, 5000]:

    series_sum = mp.fsum([
        (
            mp.mpf(2) / ((m + 1) * (m + j + 2))
            * mp.fsum([
                mp.mpf(k - 1) / (m + k)
                for k in range(1, j + 1)
            ])
        ) * z**j
        for j in range(501)
    ])

    Q = (
        m**3 * (1 - z)**3
        / (2 * z**2)
        * series_sum
    )

    T = m**3 * (
        Q - 1 + A_exact / m - B_exact / m**2
    )

    print(
    f"{m:8d} "
    f"{mp.nstr(m * (m * (T - C_exact) - D_exact), 16):>25}"
    )

print("\nThird-order residual diagnostic completed!")
