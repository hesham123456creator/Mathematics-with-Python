import mpmath as mp

mp.mp.dps = 80


def beta(x):
    return (
        mp.digamma((x + 1) / 2)
        - mp.digamma(x / 2)
    ) / 2


def M(mu, x):
    return mp.log1p(1 / (x + mu)) + 2 / (x * (x + 1))


def H_integral(mu, x):
    def integrand(t):
        if t == 0:
            return 2 * (1 - mu)

        kernel = (
            mp.exp(-(mu + 1) * t)
            * (
                mp.exp(2 * t)
                - 1
                - 2 * t * mp.exp(mu * t)
            )
            * mp.exp(-x * t)
            / (t * (1 + mp.exp(t)))
        )
        return kernel

    return mp.quad(integrand, [0, 1, mp.inf])


def main():
    print("=" * 78)
    print("2017 LEMMA 2.1: INDEPENDENT INTEGRAL IDENTITY CHECK")
    print("H_mu(x) = M(mu,x) - G(x)")
    print("=" * 78)

    test_points = [
        mp.mpf("0.5"),
        mp.mpf("1"),
        mp.mpf("2"),
        mp.mpf("5"),
        mp.mpf("10"),
        mp.mpf("20"),
    ]

    tolerance = mp.mpf("1e-60")
    all_passed = True

    for mu in (1, 2):
        print(f"\nmu = {mu}")
        print("-" * 78)

        for x in test_points:
            G = 2 * beta(x)
            direct = M(mu, x) - G
            integral = H_integral(mu, x)
            error = abs(direct - integral)

            sign_ok = direct > 0 if mu == 1 else direct < 0
            identity_ok = error < tolerance

            all_passed = all_passed and sign_ok and identity_ok

            print(
                f"x={str(x):>5}  "
                f"H_direct={mp.nstr(direct, 18):>24}  "
                f"H_integral={mp.nstr(integral, 18):>24}"
            )
            print(
                f"       error={mp.nstr(error, 8):>12}  "
                f"sign={'PASS' if sign_ok else 'FAIL'}  "
                f"identity={'PASS' if identity_ok else 'FAIL'}"
            )

    print("\n" + "=" * 78)
    print("OVERALL:", "PASS" if all_passed else "FAIL")
    print("Precision:", mp.mp.dps, "decimal digits")
    print("=" * 78)

    if not all_passed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
