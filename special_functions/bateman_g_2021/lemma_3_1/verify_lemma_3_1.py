import mpmath as mp

mp.mp.dps = 80

def bateman_g(x):
    return mp.digamma((x + 1) / 2) - mp.digamma(x / 2)

def M_L(x):
    gamma_ratio = mp.gamma(x + mp.mpf("0.5")) / mp.gamma(x + 1)
    exponent = -(mp.atan(2 * mp.sqrt(2) * x) - mp.pi / 2) / (2 * mp.sqrt(2))
    return gamma_ratio * mp.sqrt(x) * mp.exp(exponent)

def logarithmic_derivative(x):
    return (
        bateman_g(2 * x)
        - 1 / (2 * x)
        - 1 / (8 * x**2 + 1)
    )

test_points = [
    mp.mpf("0.001"),
    mp.mpf("0.01"),
    mp.mpf("0.1"),
    mp.mpf("0.5"),
    mp.mpf("1"),
    mp.mpf("2"),
    mp.mpf("5"),
    mp.mpf("10"),
    mp.mpf("20"),
    mp.mpf("100"),
    mp.mpf("1000"),
]

print("LEMMA 3.1 — HIGH-PRECISION NUMERICAL VERIFICATION")
print(f"Working precision: {mp.mp.dps} decimal digits")
print("-" * 78)

all_passed = True

for x in test_points:
    m = M_L(x)
    d = logarithmic_derivative(x)
    inequality_holds = m < 1
    derivative_positive = d > 0

    if not (inequality_holds and derivative_positive):
        all_passed = False

    print(f"x = {mp.nstr(x, 8)}")
    print(f"  M_L(x)                 = {mp.nstr(m, 30)}")
    print(f"  1 - M_L(x)             = {mp.nstr(1 - m, 15)}")
    print(f"  M_L'(x)/M_L(x)         = {mp.nstr(d, 25)}")
    print(f"  Inequality (46):       {'PASS' if inequality_holds else 'FAIL'}")
    print(f"  Derivative positivity: {'PASS' if derivative_positive else 'FAIL'}")
    print()

print("-" * 78)
print("LIMIT CHECKS")

for x in [mp.mpf("100"), mp.mpf("1000"), mp.mpf("10000")]:
    print(f"1 - M_L({mp.nstr(x, 8)}) = {mp.nstr(1 - M_L(x), 20)}")

print("-" * 78)
print("FINAL RESULT:", "PASS" if all_passed else "FAIL")
