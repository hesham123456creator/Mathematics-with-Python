
import mpmath as mp

mp.mp.dps = 50


def G_digamma(h, x):
    return mp.digamma((x + h) / 2) - mp.digamma(x / 2)


def G_series(h, x):
    return mp.nsum(
        lambda n: 2 * h / ((x + 2*n) * (x + h + 2*n)),
        [0, mp.inf]
    )


tests = [
    (mp.mpf("0.5"), mp.mpf("0.7")),
    (mp.mpf("1.0"), mp.mpf("1.3")),
    (mp.mpf("1.5"), mp.mpf("2.0")),
    (mp.mpf("1.9"), mp.mpf("0.25")),
    (mp.mpf("0.25"), mp.mpf("5.0")),
]

print("=" * 75)
print("LEMMA 2.4 — TWO-WAY NUMERICAL VERIFICATION")
print("=" * 75)

all_passed = True

for h, x in tests:
    g1 = G_digamma(h, x)
    g2 = G_series(h, x)

    error = abs(g1 - g2)
    passed = error < mp.mpf("1e-40")
    all_passed = all_passed and passed

    print(f"\nh = {h}, x = {x}")
    print(f"Digamma = {mp.nstr(g1, 45)}")
    print(f"Series  = {mp.nstr(g2, 45)}")
    print(f"Error   = {mp.nstr(error, 8)}")
    print("STATUS:", "PASS" if passed else "FAIL")

print("\n" + "=" * 75)
print("FINAL RESULT:", "PASS" if all_passed else "FAIL")
print("=" * 75)
