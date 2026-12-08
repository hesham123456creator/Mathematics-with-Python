import mpmath as mp

mp.mp.dps = 40


def beta_hyper(x):
    """Hypergeometric representation of the Nielsen beta function."""
    return mp.hyper([1, x], [x + 1], -1) / x

def beta_hyper_pfaff(x):
    """Hypergeometric representation obtained from Pfaff's transformation."""
    return mp.hyper([1, 1], [x + 1], mp.mpf("0.5")) / (2 * x)

def beta_derivative_hyper(x, m):
    """
    Generalized hypergeometric representation of
    the m-th derivative of the Nielsen beta function.
    """
    if x <= 0:
        raise ValueError("x must be positive.")

    if m < 0 or not isinstance(m, int):
        raise ValueError("m must be a nonnegative integer.")

    numerator = [1] + [x] * (m + 1)
    denominator = [x + 1] * (m + 1)

    return (
        (-1)**m * mp.factorial(m) / x**(m + 1)
        * mp.hyper(numerator, denominator, -1)
    )


def beta_derivative_integral(x, m):
    """Independent integral representation of the m-th derivative."""
    return mp.quad(
        lambda t: t**(x - 1) * mp.log(t)**m / (1 + t),
        [0, 1]
    )


def beta_digamma_mp(x):
    """Independent digamma representation."""
    return (
        mp.digamma((x + 1) / 2)
        - mp.digamma(x / 2)
    ) / 2



def main():

    x_values = [mp.mpf("0.5"), 1, 2, 5]

    print("=" * 100)
    print("HYPERGEOMETRIC REPRESENTATIONS OF THE NIELSEN BETA FUNCTION")
    print("=" * 100)

    # 1. Original hypergeometric representation
    print("\n1. Verification of the original hypergeometric identity")
    print("-" * 100)

    for x in x_values:
        exact = beta_digamma_mp(x)
        hyper = beta_hyper(x)

        print(
            f"x = {mp.nstr(x, 4):>4} | "
            f"Digamma = {mp.nstr(exact, 25)} | "
            f"Hypergeometric = {mp.nstr(hyper, 25)} | "
            f"Residual = {mp.nstr(abs(exact-hyper), 5)}"
        )

    # 2. Pfaff representation
    print("\n2. Verification of Pfaff's hypergeometric transformation")
    print("-" * 100)

    for x in x_values:
        exact = beta_digamma_mp(x)
        pfaff = beta_hyper_pfaff(x)

        print(
            f"x = {mp.nstr(x, 4):>4} | "
            f"Digamma = {mp.nstr(exact, 25)} | "
            f"Pfaff = {mp.nstr(pfaff, 25)} | "
            f"Residual = {mp.nstr(abs(exact-pfaff), 5)}"
        )

    # 3. Derivative formulas
    print("\n3. Verification of the derivative formulas")
    print("-" * 100)

    for m in range(5):
        print(f"\nDerivative order m = {m}")

        for x in x_values:
            hyper = beta_derivative_hyper(x, m)
            integral = beta_derivative_integral(x, m)

            residual = abs(hyper - integral)

            print(
                f"x = {mp.nstr(x, 4):>4} | "
                f"Hypergeometric = {mp.nstr(hyper, 20)} | "
                f"Integral = {mp.nstr(integral, 20)} | "
                f"Residual = {mp.nstr(residual, 5)}"
            )

    # 4. Complete monotonicity
    print("\n4. Complete monotonicity numerical test")
    print("-" * 100)

    for m in range(6):
        x = mp.mpf("2")
        value = beta_derivative_hyper(x, m)

        print(
            f"m = {m:2d} | "
            f"(-1)^m beta^(m)(2) = "
            f"{mp.nstr((-1)**m * value, 25)} | "
            f"Positive: {value * (-1)**m > 0}"
        )


if __name__ == "__main__":
    main()

def main():

    x_values = [mp.mpf("0.5"), 1, 2, 5]

    print("=" * 100)
    print("HYPERGEOMETRIC REPRESENTATIONS OF THE NIELSEN BETA FUNCTION")
    print("=" * 100)

    # 1. Original hypergeometric representation
    print("\n1. Verification of the original hypergeometric identity")
    print("-" * 100)

    for x in x_values:
        exact = beta_digamma_mp(x)
        hyper = beta_hyper(x)

        print(
            f"x = {mp.nstr(x, 4):>4} | "
            f"Digamma = {mp.nstr(exact, 25)} | "
            f"Hypergeometric = {mp.nstr(hyper, 25)} | "
            f"Residual = {mp.nstr(abs(exact-hyper), 5)}"
        )

    # 2. Pfaff representation
    print("\n2. Verification of Pfaff's hypergeometric transformation")
    print("-" * 100)

    for x in x_values:
        exact = beta_digamma_mp(x)
        pfaff = beta_hyper_pfaff(x)

        print(
            f"x = {mp.nstr(x, 4):>4} | "
            f"Digamma = {mp.nstr(exact, 25)} | "
            f"Pfaff = {mp.nstr(pfaff, 25)} | "
            f"Residual = {mp.nstr(abs(exact-pfaff), 5)}"
        )

    # 3. Derivative formulas
    print("\n3. Verification of the derivative formulas")
    print("-" * 100)

    for m in range(5):
        print(f"\nDerivative order m = {m}")

        for x in x_values:
            hyper = beta_derivative_hyper(x, m)
            integral = beta_derivative_integral(x, m)

            residual = abs(hyper - integral)

            print(
                f"x = {mp.nstr(x, 4):>4} | "
                f"Hypergeometric = {mp.nstr(hyper, 20)} | "
                f"Integral = {mp.nstr(integral, 20)} | "
                f"Residual = {mp.nstr(residual, 5)}"
            )

    # 4. Complete monotonicity
    print("\n4. Complete monotonicity numerical test")
    print("-" * 100)

    for m in range(6):
        x = mp.mpf("2")
        value = beta_derivative_hyper(x, m)

        print(
            f"m = {m:2d} | "
            f"(-1)^m beta^(m)(2) = "
            f"{mp.nstr((-1)**m * value, 25)} | "
            f"Positive: {value * (-1)**m > 0}"
        )


if __name__ == "__main__":
    main()
