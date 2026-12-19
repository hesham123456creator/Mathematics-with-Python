import sympy as sp

r = sp.sqrt(6)

l = [
    25920 - 10080*r,
    197856 - 75408*r,
    677952 - 257008*r,
    1367472 - 520800*r,
    1777284 - 666478*r,
    1535268 - 502094*r,
    879720 - 127639*r,
    321960 + 145938*r,
    66960 + 180403*r,
    4596 + 95742*r,
    -864 + 28431*r,
    -144 + 4590*r,
    315*r
]

u = [
    -207466560 + 113432160*r,
    -585268704 + 582357840*r,
    -729011328 + 1250421968*r,
    -523396080 + 1539421184*r,
    -235893516 + 1231511026*r,
    -67175076 + 680979590*r,
    -10943256 + 268473813*r,
    -465384 + 76331554*r,
    195912 + 15574939*r,
    44364 + 2228562*r,
    4032 + 212571*r,
    144 + 12150*r,
    315*r
]

all_pass = True

for name, coeffs in [("l", l), ("u", u)]:
    print(f"\nPolynomial {name}")
    print("-" * 45)
    for i, coeff in enumerate(coeffs):
        positive = coeff.is_positive
        all_pass = all_pass and positive
        print(f"x^{i:2d}: positive = {positive}")

    print(f"All coefficients positive: {all(c.is_positive for c in coeffs)}")

print("\nOVERALL RESULT:", "PASS" if all_pass else "FAIL")
