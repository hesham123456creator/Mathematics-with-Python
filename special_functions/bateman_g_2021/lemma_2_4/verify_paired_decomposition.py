
"""Exact verification of the paired Bernoulli decomposition in Lemma 2.4."""

import sympy as sp


def direct_kernel_coefficient(m, s):
    """Coefficient of t**(s+4*m-1) from the original kernel."""
    n = s + 4*m - 1
    result = sp.Integer(0)

    for k in range(1, 2*m):
        result += (
            2 * (2**(2*k) - 1) * sp.bernoulli(2*k)
            / (sp.factorial(2*k) * sp.factorial(n - 2*k + 1))
        )

    result -= sp.Rational(1, sp.factorial(n))
    return sp.simplify(result)


def paper_tail_coefficient(m, s):
    """Coefficient in the rearranged expression on page 978."""
    n = s + 4*m - 1

    result = sp.Rational(s + 4*m - 3, 2 * sp.factorial(n))

    for k in range(2, 2*m):
        result += (
            2 * (2**(2*k) - 1) * sp.bernoulli(2*k)
            / (
                sp.factorial(2*k)
                * sp.factorial(s + 4*m - 2*k)
            )
        )

    return sp.simplify(result)


def paired_decomposition(m, s):
    """Residual positive term plus Bernoulli pairs."""
    n = s + 4*m - 1

    result = sp.Rational(s + 4*m - 3, 2 * sp.factorial(n))

    for j in range(1, m):
        negative_term = (
            2 * (2**(4*j) - 1) * sp.bernoulli(4*j)
            / (
                sp.factorial(4*j)
                * sp.factorial(s + 4*(m-j))
            )
        )

        positive_term = (
            2 * (2**(4*j + 2) - 1) * sp.bernoulli(4*j + 2)
            / (
                sp.factorial(4*j + 2)
                * sp.factorial(s + 4*(m-j) - 2)
            )
        )

        result += negative_term + positive_term

    return sp.simplify(result)


def verify():
    print("LEMMA 2.4: EXACT PAIRED DECOMPOSITION")
    print("=" * 58)

    all_passed = True

    for m in range(1, 9):
        for s in range(0, 21):
            direct = direct_kernel_coefficient(m, s)
            paper = paper_tail_coefficient(m, s)
            paired = paired_decomposition(m, s)

            if not (direct == paper == paired):
                print(f"FAIL: m={m}, s={s}")
                print("Direct: ", direct)
                print("Paper:  ", paper)
                print("Paired: ", paired)
                all_passed = False
                break

        if all_passed:
            print(f"m={m}: PASS")

    print("=" * 58)
    print("FINAL RESULT:", "PASS" if all_passed else "FAIL")


if __name__ == "__main__":
    verify()
