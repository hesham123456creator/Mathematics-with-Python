import mpmath as mp

mp.mp.dps = 50


def G_general(h, x):
    """Generalized Bateman G-function."""
    return mp.digamma((x + h) / 2) - mp.digamma(x / 2)


def verify_corrected(h, x, m):
    """Test the corrected consequence of Lemma 2.2."""
    lhs = G_general(h, m * x)
    rhs = sum(
        G_general(h / m, x + mp.mpf(2) * r / m)
        for r in range(m)
    ) / m
    return lhs, rhs, abs(lhs - rhs)


def verify_printed(x, m):
    """Test Corollary 2.3 exactly as printed in the paper."""
    lhs = G_general(1, m * x)
    rhs = sum(
        G_general(1, x + mp.mpf(2) * r / m)
        for r in range(m)
    ) / m
    return lhs, rhs, abs(lhs - rhs)


tests = [
    (mp.mpf("0.5"), mp.mpf("0.7"), 2),
    (mp.mpf("1.0"), mp.mpf("1.3"), 3),
    (mp.mpf("1.5"), mp.mpf("2.0"), 4),
    (mp.mpf("1.9"), mp.mpf("0.25"), 5),
]

print("=" * 65)
print("COROLLARY 2.3: NUMERICAL VERIFICATION")
print("=" * 65)

print("\nA. Corrected consequence of Lemma 2.2")
print("-" * 65)

for h, x, m in tests:
    lhs, rhs, error = verify_corrected(h, x, m)
    status = "PASS" if error < mp.mpf("1e-45") else "FAIL"
    print(
        f"h={h}, x={x}, m={m}, "
        f"error={mp.nstr(error, 8)}: {status}"
    )

print("\nB. Formula printed as Corollary 2.3")
print("-" * 65)

x = mp.mpf("0.7")
m = 2
lhs, rhs, error = verify_printed(x, m)

print(f"x={x}, m={m}")
print(f"LHS = {mp.nstr(lhs, 45)}")
print(f"RHS = {mp.nstr(rhs, 45)}")
print(f"Absolute difference = {mp.nstr(error, 12)}")

if error > mp.mpf("1e-10"):
    print("RESULT: Printed formula does not hold for this test.")
else:
    print("RESULT: Printed formula passes this test.")

print("\nVerification completed.")
