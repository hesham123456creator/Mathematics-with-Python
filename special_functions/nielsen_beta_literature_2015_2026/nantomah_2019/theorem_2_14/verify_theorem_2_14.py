import mpmath as mp
import numpy as np

mp.mp.dps = 80


def beta(x):
    """Nielsen beta function for positive real x."""
    return mp.quad(
        lambda t: mp.exp(-x * t) / (1 + mp.exp(-t)),
        [0, mp.inf],
    )


def log_gamma_ratio(x):
    """Logarithm of the Gamma ratio in Theorem 2.14."""
    return (
        mp.loggamma(x / 2)
        + mp.loggamma(x / 2 + 1)
        - 2 * mp.loggamma(x / 2 + mp.mpf("0.5"))
    )


def main():
    points = np.logspace(-8, 8, 1000)

    lower_margins = []
    upper_margins = []

    for value in points:
        x = mp.mpf(str(value))

        lower = beta(x + 1)
        middle = log_gamma_ratio(x)
        upper = beta(x)

        lower_margin = middle - lower
        upper_margin = upper - middle

        if not (lower_margin > 0 and upper_margin > 0):
            raise AssertionError(
                f"FAIL at x={mp.nstr(x, 12)}: "
                f"lower margin={mp.nstr(lower_margin, 20)}, "
                f"upper margin={mp.nstr(upper_margin, 20)}"
            )

        lower_margins.append((lower_margin, x))
        upper_margins.append((upper_margin, x))

    min_lower, x_lower = min(lower_margins, key=lambda item: item[0])
    min_upper, x_upper = min(upper_margins, key=lambda item: item[0])

    print("THEOREM 2.14 — NUMERICAL VERIFICATION")
    print(f"Precision: {mp.mp.dps} decimal digits")
    print(f"Number of test points: {len(points)}")
    print("Test interval: [1e-8, 1e8]")
    print("Lower inequality: PASS")
    print("Upper inequality: PASS")
    print(f"Minimum lower margin: {mp.nstr(min_lower, 15)}")
    print(f"Location: x = {mp.nstr(x_lower, 12)}")
    print(f"Minimum upper margin: {mp.nstr(min_upper, 15)}")
    print(f"Location: x = {mp.nstr(x_upper, 12)}")
    print("RESULT: PASS")


if __name__ == "__main__":
    main()
