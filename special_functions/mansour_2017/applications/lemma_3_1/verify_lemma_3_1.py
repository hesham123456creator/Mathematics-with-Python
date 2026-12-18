from pathlib import Path
import csv
import mpmath as mp

mp.mp.dps = 80

ROOT = Path(__file__).resolve().parent
CSV_FILE = ROOT / "numerical_results.csv"

PARAMETERS = [
    (1, mp.mpf("0")),
    (1, mp.mpf("0.5")),
    (2, mp.mpf("0.25")),
    (3, mp.mpf("1.2")),
    (4, mp.mpf("-0.5")),
    (1, mp.mpf("3")),
]

ORDERS = [1, 2, 3, 4]
N_PARTIAL = 100_000


def bateman_g(x):
    """Bateman G-function for x > 0."""
    return mp.digamma((x + 1) / 2) - mp.digamma(x / 2)


def exact_tail(n, l):
    """Absolute value of the infinite alternating tail."""
    x = l + n + 1
    return bateman_g(x) / 2


def coefficient(r):
    """Bernoulli coefficient in the expansion of G(x) - 1/x."""
    return (2 ** (2 * r) - 1) * mp.bernoulli(2 * r) / r


def bounds(x, m):
    """Corrected lower and upper bounds for G(x)/2."""
    lower = 1 / (2 * x)
    upper = 1 / (2 * x)

    for r in range(1, 2 * m + 1):
        lower += coefficient(r) / (2 * x ** (2 * r))

    for r in range(1, 2 * m):
        upper += coefficient(r) / (2 * x ** (2 * r))

    return lower, upper


def direct_partial_sum(n, l, N):
    """Finite alternating partial sum from r=n+1 through N."""
    return mp.fsum(
        (-1) ** (r - 1) / (r + l)
        for r in range(n + 1, N + 1)
    )


def main():
    rows = []
    inequality_checks = 0
    direct_checks = 0

    print("LEMMA 3.1 — HIGH-PRECISION VERIFICATION")
    print(f"Working precision: {mp.mp.dps} decimal digits")
    print(f"Direct partial-sum endpoint: N = {N_PARTIAL}")
    print()

    for n, l in PARAMETERS:
        x = l + n + 1
        actual = exact_tail(n, l)

        partial = direct_partial_sum(n, l, N_PARTIAL)
        direct_error = abs(abs(partial) - actual)
        direct_bound = 1 / (N_PARTIAL + 1 + l)

        direct_pass = direct_error <= direct_bound
        direct_checks += int(direct_pass)

        print(f"n={n}, l={mp.nstr(l, 8)}, x={mp.nstr(x, 8)}")
        print(
            "  Direct series error:",
            mp.nstr(direct_error, 12),
            " bound:",
            mp.nstr(direct_bound, 12),
            " PASS" if direct_pass else " FAIL",
        )

        if not direct_pass:
            raise AssertionError("Direct alternating-series check failed.")

        for m in ORDERS:
            lower, upper = bounds(x, m)
            passed = lower < actual < upper
            inequality_checks += int(passed)

            print(
                f"  m={m}: lower={mp.nstr(lower, 16)}, "
                f"actual={mp.nstr(actual, 16)}, "
                f"upper={mp.nstr(upper, 16)} "
                f"{'PASS' if passed else 'FAIL'}"
            )

            if not passed:
                raise AssertionError(
                    f"Corrected inequality failed for n={n}, l={l}, m={m}"
                )

            rows.append({
                "n": n,
                "l": mp.nstr(l, 30),
                "x": mp.nstr(x, 30),
                "m": m,
                "lower_bound": mp.nstr(lower, 50),
                "exact_tail": mp.nstr(actual, 50),
                "upper_bound": mp.nstr(upper, 50),
                "direct_partial_sum": mp.nstr(abs(partial), 50),
                "direct_error": mp.nstr(direct_error, 30),
                "direct_error_bound": mp.nstr(direct_bound, 30),
            })

        print()

    with CSV_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    print("ASYMPTOTIC LEADING-COEFFICIENT CHECK")
    for x in [mp.mpf(100), mp.mpf(500), mp.mpf(1000)]:
        value = x * (bateman_g(x) / 2)
        print(
            f"x={x}: x*G(x)/2 = {mp.nstr(value, 30)} "
            f"(limit = 0.5)"
        )

    print()
    print("FIRST BERNOULLI CORRECTION CHECK")
    print("Theoretical limit: 1/4 =", mp.nstr(mp.mpf(1) / 4, 30))
    for x in [mp.mpf(100), mp.mpf(500), mp.mpf(1000)]:
        correction = x**2 * (bateman_g(x) / 2 - 1 / (2*x))
        print(f"x={x}: scaled correction = {mp.nstr(correction, 30)}")

    print()
    print(f"Direct-series checks: {direct_checks}/{len(PARAMETERS)}")
    print(f"Inequality checks: {inequality_checks}/"
          f"{len(PARAMETERS) * len(ORDERS)}")
    print(f"CSV saved to: {CSV_FILE}")

    if direct_checks != len(PARAMETERS):
        raise AssertionError("Not all direct checks passed.")

    if inequality_checks != len(PARAMETERS) * len(ORDERS):
        raise AssertionError("Not all inequality checks passed.")

    print("OVERALL NUMERICAL VERIFICATION: PASS")


if __name__ == "__main__":
    main()
