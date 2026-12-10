
import mpmath as mp
from decimal import Decimal

iv = mp.iv
iv.dps = 40


def H_interval(T):
    """Interval evaluation of H(t)."""

    q = iv.exp(-T)

    K_prime = (
        -1 / T**2
        + iv.exp(-T / 2) * (1 + q)
        / (2 * (1 - q)**2)
    )

    P = q * (
        sum(
            iv.mpf(n) / (2**n) * (1 - q)**(n - 1)
            for n in range(1, 7)
        )
        + iv.mpf(14) / 128 * (1 - q)**6
    )

    return 12 * K_prime - P


def verify_sign(a, b, step, positive=True):
    """Certify the sign on a compact interval."""

    a = Decimal(a)
    b = Decimal(b)
    step = Decimal(step)

    length = b - a
    count = int(length // step) + int(length % step != 0)

    for i in range(count):
        left = a + i * step
        right = min(left + step, b)

        T = iv.mpf([str(left), str(right)])
        H = H_interval(T)

        if positive:
            if not (iv.mpf(0) < H.a):
                print("FAIL: positivity not certified")
                print("Interval:", left, right)
                print("H enclosure:", H)
                return False
        else:
            if not (H.b < iv.mpf(0)):
                print("FAIL: negativity not certified")
                print("Interval:", left, right)
                print("H enclosure:", H)
                return False

    print(
        f"PASS: sign certified on [{a}, {b}] "
        f"using {count} subintervals."
    )
    return True


if __name__ == "__main__":

    print("RIGOROUS INTERVAL SIGN VERIFICATION")
    print("=" * 60)

    positive_ok = verify_sign(
        "1", "5.16", "0.001", positive=True
    )

    negative_ok = verify_sign(
        "5.18", "20", "0.001", positive=False
    )

    print("=" * 60)
    print("Positive interval:", positive_ok)
    print("Negative interval:", negative_ok)


def H_prime_interval(T):
    """Interval evaluation of H'(t)."""

    q = iv.exp(-T)

    g = (
        iv.exp(-T / 2) * (1 + q)
        / (2 * (1 - q)**2)
    )

    K_second = (
        2 / T**3
        + g * (
            -iv.mpf(1) / 2
            - q / (1 + q)
            - 2 * q / (1 - q)
        )
    )

    F = (
        sum(
            iv.mpf(n) / (2**n) * (1 - q)**(n - 1)
            for n in range(1, 7)
        )
        + iv.mpf(14) / 128 * (1 - q)**6
    )

    F_prime = (
        sum(
            iv.mpf(n) / (2**n) * (n - 1)
            * q * (1 - q)**(n - 2)
            for n in range(2, 7)
        )
        + iv.mpf(14) / 128 * 6 * q * (1 - q)**5
    )

    P_prime = -q * F + q * F_prime

    return 12 * K_second - P_prime


if __name__ == "__main__":

    print("\nDERIVATIVE SIGN VERIFICATION")
    print("=" * 60)


    a = Decimal("5.16")
    b =  Decimal("5.18")
    step =  Decimal("0.001")

    length = b - a
    count = int(length // step) + int(length % step != 0)
    decreasing_ok = True

    for i in range(count):
        left = a + i * step
        right = min(left + step, b)

        T = iv.mpf([str(left), str(right)])
        Hp = H_prime_interval(T)

        if not (Hp.b < iv.mpf(0)):
            print("FAIL:", left, right, Hp)
            decreasing_ok = False
            break

    if decreasing_ok:
        print(
            "PASS: H'(t) < 0 on [5.16, 5.18]"
        )

    print("Uniqueness in bracket:", decreasing_ok)

if __name__ == "__main__":

    print("\nVERIFICATION NEAR THE ORIGIN")
    print("=" * 60)

    near_origin_ok = verify_sign(
        "0.1", "1", "0.001", positive=True
    )

    print("Near-origin interval:", near_origin_ok)


import sympy as sp


def Kprime_coefficients():
    """Exact Taylor coefficients through degree 20."""

    z = sp.symbols("z")

    expr = (
        -1 / z**2
        + sp.cosh(z / 2) / (4 * sp.sinh(z / 2)**2)
    )

    series = sp.series(expr, z, 0, 22).removeO()
    poly = sp.Poly(series, z)

    coeffs = []

    for k in range(21):
        c = poly.coeff_monomial(z**k)
        num, den = sp.fraction(c)
        coeffs.append(iv.mpf(int(num)) / int(den))

    return coeffs


def H_interval_stable(T, right):
    """Stable interval evaluation with a rigorous Taylor remainder."""

    coeffs = Kprime_coefficients()

    # Horner evaluation of the Taylor polynomial
    Kp = iv.mpf(0)

    for c in reversed(coeffs):
        Kp = Kp * T + c

    # Cauchy remainder bound, multiplied by 15
    b = iv.mpf(str(right))
    err = 15 * (b / 2)**21 / (1 - b / 2)
    remainder = iv.mpf([-1, 1]) * err

    q = iv.exp(-T)

    P = q * (
        sum(
            iv.mpf(n) / (2**n) * (1 - q)**(n - 1)
            for n in range(1, 7)
        )
        + iv.mpf(14) / 128 * (1 - q)**6
    )

    return 12 * Kp + remainder - P


def verify_stable_origin_interval():
    a =  Decimal("0.1")
    b =  Decimal("1")
    step =  Decimal("0.001")

    length = b - a
    count = int(length // step) + int(length % step != 0)

    for i in range(count):
        left = a + i * step
        right = min(left + step, b)

        T = iv.mpf([str(left), str(right)])
        H = H_interval_stable(T, right)

        if not (iv.mpf(0) < H.a):
            print("FAIL:", left, right)
            print("H enclosure:", H)
            return False

    print(
        f"PASS: stable positivity certified on "
        f"[{a}, {b}] using {count} subintervals."
    )

    return True


if __name__ == "__main__":

    print("\nSTABLE NEAR-ORIGIN VERIFICATION")
    print("=" * 60)

    stable_ok = verify_stable_origin_interval()

    print("Stable interval result:", stable_ok)


def verify_analytical_origin_certificate():
    """
    Analytical positivity certificate for 0 < t <= 0.1.

    H(t) = sum(h_k*t**k, k=2,...,21) + R_21(t),
    with h_2 = 13/160, h_3 = 0, |h_k| < 2 for k=4,...,21,
    and |R_21(t)| <= 600000*(t/2)^22/(1-t/2).
    """

    print("\nANALYTICAL NEAR-ORIGIN CERTIFICATE")
    print("=" * 60)

    z = sp.symbols("z")
    q = sp.exp(-z)

    Kp = (
        -1 / z**2
        + sp.cosh(z / 2) / (4 * sp.sinh(z / 2)**2)
    )

    F = (
        sum(
            sp.Rational(n, 2**n) * (1 - q)**(n - 1)
            for n in range(1, 7)
        )
        + sp.Rational(14, 128) * (1 - q)**6
    )

    H_series = sp.series(12 * Kp - q * F, z, 0, 22).removeO()
    H_poly = sp.Poly(H_series, z)

    h2 = H_poly.coeff_monomial(z**2)
    h3 = H_poly.coeff_monomial(z**3)

    h0 = H_poly.coeff_monomial(z**0)
    h1 = H_poly.coeff_monomial(z**1)

    coefficient_ok = (
        h0 == 0
        and h1 == 0
        and h2 == sp.Rational(13, 160)
        and h3 == 0
        and all(
            abs(H_poly.coeff_monomial(z**k)) < 2
            for k in range(4, 22)
        )
    )

    print("Taylor coefficient verification:", coefficient_ok)
    print("h_2 =", h2)
    print("h_3 =", h3)

    # Cauchy bound for P on |z| = 2:
    # |q| < 8 and |1-q| < 9.
    P_bound = 8 * (
        sum(
            sp.Rational(n, 2**n) * 9**(n - 1)
            for n in range(1, 7)
        )
        + sp.Rational(14, 128) * 9**6
    )

    total_bound = 15 + P_bound
    cauchy_ok = total_bound < 600000

    print("Cauchy bound for |H(z)|:", total_bound)
    print("Cauchy bound below 600000:", cauchy_ok)

    # Exact lower bound B(0.1).
    t = sp.Rational(1, 10)

    B = (
        sp.Rational(13, 160)
        - 2 * t**2 / (1 - t)
        - sp.Rational(600000, 2**22)
        * t**20 / (1 - t / 2)
    )

    lower_bound_ok = B > 0

    print("Exact B(0.1):", B)
    print("B(0.1) =", sp.N(B, 30))
    print("Positive lower bound:", lower_bound_ok)

    result = coefficient_ok and cauchy_ok and lower_bound_ok

    print("-" * 60)
    print("ANALYTICAL ORIGIN CERTIFICATE:", "PASS" if result else "FAIL")

    if result:
        print("Conclusion: H(t) > 0 for every 0 < t <= 0.1.")

    return result


if __name__ == "__main__":
    verify_analytical_origin_certificate()
