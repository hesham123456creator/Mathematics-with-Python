import mpmath as mp

mp.mp.dps = 80


def bernoulli_number(n):
    return mp.mpf(-1) / 2 if n == 1 else mp.bernoulli(n)


def bernoulli_poly(n, a):
    return sum(
        mp.binomial(n, k) * bernoulli_number(k) * a ** (n-k)
        for k in range(n + 1)
    )


def generalized_bateman_g(h, x):
    def kernel(t):
        if t == 0:
            return h
        return 2 * (1 - mp.exp(-h*t)) / (1 - mp.exp(-2*t))

    return mp.quad(
        lambda t: kernel(t) * mp.exp(-x*t),
        [0, 1, mp.inf]
    )


def asymptotic_sum(h, x, terms):
    return sum(
        (-1) ** (n+1) * mp.mpf(2) ** n / n
        * (bernoulli_poly(n, h/2) - bernoulli_poly(n, 0))
        / x ** n
        for n in range(1, terms + 1)
    )


def main():
    h_values = ["0.3", "0.8", "1.2", "1.8"]
    x_values = ["10", "20", "50", "100"]

    print("Lemma 3.1: Numerical verification")
    print(f"Working precision: {mp.mp.dps} decimal digits")

    all_pass = True

    for h_text in h_values:
        h = mp.mpf(h_text)

        for x_text in x_values:
            x = mp.mpf(x_text)
            exact = generalized_bateman_g(h, x)

            approx4 = asymptotic_sum(h, x, 4)
            approx6 = asymptotic_sum(h, x, 6)

            error4 = abs(exact - approx4)
            error6 = abs(exact - approx6)

            passed = error6 < error4
            all_pass = all_pass and passed

            print(
                f"h={h_text}, x={x_text}, "
                f"error4={mp.nstr(error4, 10)}, "
                f"error6={mp.nstr(error6, 10)}, "
                f"{'PASS' if passed else 'FAIL'}"
            )

    print("\nFINAL RESULT:", "PASS" if all_pass else "FAIL")


if __name__ == "__main__":
    main()
