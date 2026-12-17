import mpmath as mp

mp.mp.dps = 80


def G(x):
    """Bateman's G-function: G(x) = 2 beta(x)."""
    return mp.digamma((x + 1) / 2) - mp.digamma(x / 2)


def M(mu, x):
    """Approximation family from Mahmoud et al. (2017)."""
    return mp.log1p(1 / (x + mu)) + 2 / (x * (x + 1))


def main():
    mus = [
        mp.mpf(1),
        mp.mpf("1.25"),
        mp.mpf("1.5"),
        mp.mpf("1.75"),
        mp.mpf(2),
    ]

    xs = [mp.mpf(10) ** k for k in range(1, 13)]

    print("=" * 72)
    print("THEOREM 2 — NUMERICAL VERIFICATION")
    print("Mahmoud, Talat and Moustafa (2017)")
    print("=" * 72)
    print(f"Precision: {mp.mp.dps} decimal digits")
    print("Normalization: G(x) = 2 beta(x)")
    print("\nRatios R_mu(x) = G(x) / M(mu,x)")
    print("-" * 72)

    for mu in mus:
        print(f"\nmu = {mp.nstr(mu, 5)}")
        print(f"{'x':>14} {'R_mu(x)':>28} {'|R_mu(x)-1|':>22}")

        for x in xs:
            ratio = G(x) / M(mu, x)
            error = abs(ratio - 1)
            print(
                f"{mp.nstr(x, 6):>14} "
                f"{mp.nstr(ratio, 18):>28} "
                f"{mp.nstr(error, 8):>22}"
            )

    print("\nEndpoint ratio M(2,x) / M(1,x)")
    print("-" * 72)

    for x in xs:
        ratio = M(2, x) / M(1, x)
        print(
            f"x = {mp.nstr(x, 6):>12}  "
            f"ratio = {mp.nstr(ratio, 25)}  "
            f"error = {mp.nstr(abs(ratio - 1), 8)}"
        )

    print("\nNUMERICAL STUDY COMPLETED")
    print("=" * 72)


if __name__ == "__main__":
    main()
