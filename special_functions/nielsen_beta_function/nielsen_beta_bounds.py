
import mpmath as mp

mp.mp.dps = 50


def nielsen_beta_exact(x):
    """Exact Nielsen beta function."""
    return (mp.digamma((x + 1) / 2) - mp.digamma(x / 2))/2


def term(x, n):
    """Positive hypergeometric series term."""
    return mp.factorial(n) / (mp.power(2, n) * mp.rf(x + 1, n))


def bounds(x, N):
    """Compute the proposed lower and upper bounds."""
    S = mp.fsum(term(x, n) for n in range(N + 1))
    a_next = term(x, N + 1)

    lower = (S + 2 * (N + x + 2) /
             (N + 2*x + 2) * a_next) / (2*x)

    upper = (S + 2*a_next) / (2*x)

    return lower, upper



def refined_bounds(x, N, m):
    """
    Refined bounds with the correctly indexed
    successive-term ratio.
    """
    S = mp.fsum(term(x, n) for n in range(N + 1))

    explicit_tail = mp.fsum(
        term(x, n) for n in range(N + 1, N + m + 1)
    )

    j = N + m + 1
    a_tail = term(x, j)

    # Correct ratio: a_(j+1) / a_j
    r = (j + 1) / (2 * (j + x + 1))

    lower = (S + explicit_tail + a_tail / (1 - r)) / (2 * x)
    upper = (S + explicit_tail + 2 * a_tail) / (2 * x)

    return lower, upper



print("\nNielsen Beta Function: Numerical Verification")
print("=" * 90)

for x in [0.25, 0.5, 1, 2, 5, 10, 20]:
    N = 5

    exact = nielsen_beta_exact(x)
    lower, upper = bounds(mp.mpf(x), N)

    print(f"\nx = {x}")
    print(f"Exact value : {mp.nstr(exact, 15)}")
    print(f"Lower bound : {mp.nstr(lower, 15)}")
    print(f"Upper bound : {mp.nstr(upper, 15)}")
    print(f"Width       : {mp.nstr(upper-lower, 10)}")
    print(f"Lower valid : {lower <= exact}")
    print(f"Upper valid : {exact <= upper}")


print("\nREFINED BOUNDS COMPARISON")
print("=" * 100)

for x in [0.25, 0.5, 1, 2, 5, 10]:
    exact = nielsen_beta_exact(mp.mpf(x))

    print(f"\n x = {x}")
    print(f" Exact beta(x) = {mp.nstr(exact, 15)}")
    print("-" * 85)
    print(f"{'m':>5} {'Lower bound':>22} {'Upper bound':>22} "
          f"{'Width':>18} {'Valid':>10}")

    for m in [1, 2, 3, 5, 10]:
        lower, upper = refined_bounds(mp.mpf(x), 5, m)
        width = upper - lower
        valid = lower <= exact <= upper

        print(
            f"{m:5d} "
            f"{mp.nstr(lower, 12):>22} "
            f"{mp.nstr(upper, 12):>22} "
            f"{mp.nstr(width, 8):>18} "
            f"{str(valid):>10}"
        )


print("\nTHEORETICAL PROPERTY VERIFICATION")
print("=" * 75)

for x in [0.25, 0.5, 1, 2, 5, 10]:
    N = 5
    previous_lower = None
    previous_upper = None

    for m in range(1, 21):
        lower, upper = refined_bounds(mp.mpf(x), N, m)

        j = N + m + 1
        predicted_width = term(mp.mpf(x), j) / (j + 2*x + 1)

        width_ok = mp.almosteq(
            upper - lower, predicted_width
        )

        lower_ok = (
            previous_lower is None or lower > previous_lower
        )
        upper_ok = (
            previous_upper is None or upper < previous_upper
        )

        assert width_ok and lower_ok and upper_ok

        previous_lower = lower
        previous_upper = upper

    print(f"x = {x}: All 20 iterations PASS")
