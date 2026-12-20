"""
High-precision numerical verification of the derivative signs
for the auxiliary functions in the Slavic inequality.

S_L'(x)/S_L(x) < 0
S_U'(x)/S_U(x) > 0

Precision: 80 decimal digits.
"""

import mpmath as mp


mp.mp.dps = 80


def bateman_g(x):
    return mp.digamma((x + 1) / 2) - mp.digamma(x / 2)


def coefficient(k):
    B = mp.bernpoly(2 * k, 0)
    return (1 - mp.mpf(1) / 2 ** (2 * k)) * B / k


def bernoulli_sum(x, n):
    return mp.fsum(
        coefficient(k) / x ** (2 * k)
        for k in range(1, n + 1)
    )


def lower_log_derivative(x, l):
    return (
        bateman_g(2 * x)
        - 1 / (2 * x)
        - bernoulli_sum(x, 2 * l - 1)
    )


def upper_log_derivative(x, m):
    return (
        bateman_g(2 * x)
        - 1 / (2 * x)
        - bernoulli_sum(x, 2 * m)
    )


test_points = [
    mp.mpf("0.5"),
    mp.mpf("1"),
    mp.mpf("2"),
    mp.mpf("5"),
    mp.mpf("10"),
    mp.mpf("20"),
]

orders = [1, 2, 3]

print("=" * 76)
print("SLAVIC INEQUALITY: DERIVATIVE SIGN VERIFICATION")
print("=" * 76)
print(f"Working precision: {mp.mp.dps} decimal digits\n")

all_pass = True

for x in test_points:
    print(f"\nx = {mp.nstr(x, 6)}")

    for order in orders:
        lower = lower_log_derivative(x, order)
        upper = upper_log_derivative(x, order)

        lower_pass = lower < 0
        upper_pass = upper > 0

        all_pass = all_pass and lower_pass and upper_pass

        print(f"  l = {order}: S_L'/S_L = {mp.nstr(lower, 12)}")
        print(f"  m = {order}: S_U'/S_U = {mp.nstr(upper, 12)}")

        print(
            f"       Lower: {'PASS' if lower_pass else 'FAIL'}"
            f" | Upper: {'PASS' if upper_pass else 'FAIL'}"
        )

print("\n" + "=" * 76)
print("FINAL RESULT:", "PASS" if all_pass else "CHECK REQUIRED")
print("=" * 76)
