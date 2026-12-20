
"""Exact Taylor-coefficient verification for Bateman G-function Lemma 2.4.

We verify that the kernel
    mu_m(t) = (1 + exp(t))*P_m(t) - (exp(t) - 1)

has all Taylor coefficients of degrees 0,...,4m-2 equal to zero,
where
    P_m(t) = sum_{k=1}^{2m-1}
             2*(2**(2*k)-1)*B_(2*k)*t**(2*k-1)/(2*k)!.

All calculations use exact SymPy rational arithmetic.
"""

import sympy as sp

t = sp.symbols("t")


def kernel_polynomial(m):
    """Return P_m(t) exactly."""
    return sp.Add(*[
        2 * (2**(2*k) - 1) * sp.bernoulli(2*k)
        * t**(2*k - 1) / sp.factorial(2*k)
        for k in range(1, 2*m)
    ])


def kernel_coefficient(m, n):
    """Exact coefficient of t**n in mu_m(t)."""
    p = kernel_polynomial(m)

    # Coefficient of (1 + exp(t))*P_m(t) - (exp(t)-1).
    coefficient = sp.Integer(0)

    for k in range(1, 2*m):
        a_k = (
            2 * (2**(2*k) - 1) * sp.bernoulli(2*k)
            / sp.factorial(2*k)
        )
        power = 2*k - 1

        if n == power:
            coefficient += a_k

        if n >= power:
            coefficient += a_k / sp.factorial(n - power)

    if n >= 1:
        coefficient -= sp.Rational(1, sp.factorial(n))

    return sp.simplify(coefficient)


def verify():
    print("LEMMA 2.4: EXACT KERNEL COEFFICIENT VERIFICATION")
    print("=" * 58)

    all_passed = True

    for m in range(1, 9):
        cancellation_results = [
            kernel_coefficient(m, n)
            for n in range(0, 4*m - 1)
        ]

        cancellation_pass = all(
            value == 0 for value in cancellation_results
        )

        first_coefficient = kernel_coefficient(m, 4*m - 1)

        print(f"\nm = {m}")
        print(f"  Coefficients checked: n = 0,...,{4*m-2}")
        print(f"  Cancellation: {'PASS' if cancellation_pass else 'FAIL'}")
        print(f"  First surviving coefficient [t^{4*m-1}]:")
        print(f"      {first_coefficient}")

        if not cancellation_pass:
            all_passed = False
            for n, value in enumerate(cancellation_results):
                if value != 0:
                    print(f"  First failed degree: n={n}, coefficient={value}")
                    break

        if first_coefficient <= 0:
            print("  First coefficient positivity: FAIL")
            all_passed = False
        else:
            print("  First coefficient positivity: PASS")

    print("\n" + "=" * 58)
    print("FINAL RESULT:", "PASS" if all_passed else "FAIL")


if __name__ == "__main__":
    verify()
