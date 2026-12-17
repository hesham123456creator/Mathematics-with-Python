"""
Numerical verification of Theorem 1
Mahmoud, Talat and Moustafa (2017).

Normalization:
    G(x) = 2 * beta(x)

Theorem 1:
    For every x > 0, there exists a unique mu in [1, 2]
    such that M(mu, x) = 2 * beta(x).
"""

import mpmath as mp

mp.mp.dps = 60


def beta(x):
    """Classical Nielsen beta function."""
    return (
        mp.digamma((x + 1) / 2)
        - mp.digamma(x / 2)
    ) / 2


def G(x):
    """Bateman's G-function: G(x) = 2 beta(x)."""
    return 2 * beta(x)


def M(mu, x):
    """Approximation family from the 2017 paper."""
    return (
        mp.log1p(1 / (x + mu))
        + 2 / (x * (x + 1))
    )


def mu_parameter(x):
    """Explicit unique parameter satisfying Theorem 1."""
    return 1 / mp.expm1(G(x + 2)) - x


def main():
    xs = [mp.mpf(10) ** k for k in range(-8, 9)]
    xs += [mp.mpf(k) / 10 for k in range(1, 101)]
    xs = sorted(set(xs))

    max_residual = mp.mpf(0)
    min_mu = mp.inf
    max_mu = -mp.inf

    for x in xs:
        gx = G(x)
        mu = mu_parameter(x)

        assert M(2, x) <= gx <= M(1, x)
        assert 1 <= mu <= 2

        residual = abs(M(mu, x) - gx)

        max_residual = max(max_residual, residual)
        min_mu = min(min_mu, mu)
        max_mu = max(max_mu, mu)

    print("=" * 55)
    print("THEOREM 1 — NUMERICAL VERIFICATION")
    print("Mahmoud, Talat and Moustafa (2017)")
    print("=" * 55)

    print(f"Precision: {mp.mp.dps} decimal digits")
    print(f"Number of test points: {len(xs)}")
    print(f"Test interval: [{xs[0]}, {xs[-1]}]")

    print("\nEndpoint inequalities: PASS")
    print("Parameter bounds: PASS")

    print(f"\nMinimum mu: {mp.nstr(min_mu, 15)}")
    print(f"Maximum mu: {mp.nstr(max_mu, 15)}")

    print(
        "Maximum residual:",
        mp.nstr(max_residual, 12)
    )

    print("\nNUMERICAL VERIFICATION: PASS")
    print("=" * 55)


if __name__ == "__main__":
    main()
