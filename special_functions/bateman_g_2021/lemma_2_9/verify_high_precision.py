import mpmath as mp

mp.mp.dps = 80

def G(x):
    return mp.digamma((x + 1)/2) - mp.digamma(x/2)

def R(x):
    return (
        4*x**5 + 34*x**4 + 98*x**3 + 99*x**2 + 3*x - 9
    ) / (4*x**2*(x + 1)*(x + 2)*(x + 3)**2)

def L2(x):
    return 16/((x + 1)*(x + 2))*(G(x + 1) - R(x))

def P(x):
    return (
        8*x**8 + 176*x**7 + 1590*x**6 + 7562*x**5
        + 20037*x**4 + 28220*x**3 + 16471*x**2
        - 1020*x - 1800
    )

def corrected(x):
    return (
        -32*(2*x + 5)*G(x + 1)
        / ((x + 1)*(x + 2)*(x + 3)*(x + 4))
        + 8*P(x) / (
            x**2*(x + 1)**2*(x + 2)**2
            *(x + 3)**2*(x + 4)**2*(x + 5)**2
        )
    )

def margin(x):
    return (
        2*x**6 + 39*x**5 + 293*x**4 + 1209*x**3
        + 2549*x**2 + 2820*x + 1800
    ) / (
        4*x**2*(x + 1)**2*(x + 2)*(x + 3)
        *(x + 4)*(x + 5)**2*(2*x + 5)
    )

print("Precision:", mp.mp.dps, "decimal digits")
print("-" * 75)

for value in ["0.1", "0.5", "1", "2", "5", "10", "20", "100"]:
    x = mp.mpf(value)
    direct = L2(x + 2) - L2(x)
    formula = corrected(x)
    error = abs(direct - formula)

    lower = 1/(x + 1) + 1/(2*(x + 1)**2) - (
        P(x) / (
            4*x**2*(x + 1)*(x + 2)*(x + 3)
            *(x + 4)*(x + 5)**2*(2*x + 5)
        )
    )

    print(f"x = {value:>5}")
    print("  direct difference :", mp.nstr(direct, 25))
    print("  corrected formula :", mp.nstr(formula, 25))
    print("  absolute error    :", mp.nstr(error, 8))
    print("  positivity margin :", mp.nstr(lower, 20))
    print("  PASS              :", error < mp.mpf("1e-65") and lower > 0)
    print()

print("All tests completed.")
