import numpy as np
import matplotlib.pyplot as plt
from scipy.special import digamma
from scipy.integrate import quad


def beta_digamma(x):
    """Ordinary Nielsen beta function."""
    return 0.5 * (
        digamma((x + 1) / 2) - digamma(x / 2)
    )


def beta_series(x, tol=1e-14, max_terms=10000):
    """Euler-accelerated series representation."""
    if x <= 0:
        raise ValueError("x must be positive.")

    term = 1.0 / (2.0 * x)
    total = term

    for k in range(1, max_terms):
        term *= k / (2.0 * (x + k))
        total += term

        if term < tol * abs(total):
            break

    return total

def beta_integral(x):
    """Nielsen beta function using its integral representation."""
    from scipy.integrate import quad

    if x <= 0:
        raise ValueError("x must be positive.")

    result, _ = quad(
        lambda t: t**(x - 1) / (1 + t),
        0,
        1,
        epsabs=1e-13,
        epsrel=1e-13
    )

    return result

def beta_positivity(x):
    """Check positivity of the Nielsen beta function."""
    return beta_digamma(x) > 0

def beta_derivative(x):
    """First derivative of the Nielsen beta function."""
    from scipy.integrate import quad

    if x <= 0:
        raise ValueError("x must be positive.")

    result, _ = quad(
        lambda t: t**(x - 1) * np.log(t) / (1 + t),
        0,
        1,
        epsabs=1e-12,
        epsrel=1e-12
    )

    return result

def beta_second_derivative(x):
    """Second derivative of the Nielsen beta function."""
    from scipy.integrate import quad

    if x <= 0:
        raise ValueError("x must be positive.")

    result, _ = quad(
        lambda t: t**(x - 1) * (np.log(t)**2) / (1 + t),
        0,
        1,
        epsabs=1e-12,
        epsrel=1e-12
    )

    return result

def beta_asymptotic(x, order=4):
    """Asymptotic approximation of the Nielsen beta function."""
    if x <= 0:
        raise ValueError("x must be positive.")

    terms = [
        1 / (2 * x),
        1 / (4 * x**2),
        -1 / (8 * x**4),
        1 / (4 * x**6),
        -17 / (16 * x**8),
    ]

    return sum(terms[:order])

def beta_first_bounds(x):
    """Rigorous two-sided bounds for the ordinary Nielsen beta function."""
    if x <= 0:
        raise ValueError("x must be positive.")

    lower = (
        1 / (2 * x)
        + 1 / (4 * x**2)
        - 1 / (8 * x**4)
    )

    upper_original = (
        1 / (2 * x)
        + 1 / (4 * x**2)
    )

    upper_improved = (
        1 / (2 * x)
        + 1 / (4 * x**2)
        - 1 / (8 * x**4)
        + 1 / (4 * x**6)
    )

    upper = min(upper_original, upper_improved)

    return lower, upper


def plot_beta_bounds():
    """Plot the Nielsen beta function and its two-sided bounds."""
    x = np.linspace(0.5, 20, 500)

    beta = np.array([beta_digamma(v) for v in x])

    lower = (
        1 / (2 * x)
        + 1 / (4 * x**2)
        - 1 / (8 * x**4)
    )

    upper = (
        1 / (2 * x)
        + 1 / (4 * x**2)
    )

    plt.figure(figsize=(10, 6))

    plt.plot(x, beta, label=r'Exact $\beta(x)$', linewidth=2.5)
    plt.plot(x, lower, '--', label='Lower bound', linewidth=2)
    plt.plot(x, upper, '--', label='Upper bound', linewidth=2)

    plt.fill_between(x, lower, upper, alpha=0.15,
                     label='Bounding region')

    plt.xlabel(r'$x$', fontsize=13)
    plt.ylabel(r'$\beta(x)$', fontsize=13)
    plt.title('Nielsen Beta Function: Two-Sided Bounds', fontsize=15)

    plt.grid(True, alpha=0.3)
    plt.legend(fontsize=11)
    plt.tight_layout()

    plt.savefig('nielsen_beta_bounds.png', dpi=300)
    plt.show()

    print("\nPlot saved as nielsen_beta_bounds.png")



def beta_recurrence_residual(x):
    """Check beta(x) + beta(x+1) = 1/x."""
    return beta_digamma(x) + beta_digamma(x + 1) - 1 / x

def main():
    print("=" * 85)
    print("ORDINARY NIELSEN BETA FUNCTION")
    print("=" * 85)

    x_values = [0.5, 1, 1.5, 2, 3, 5, 10]

    print(
        f"{'x':>6} {'Digamma':>18} "
        f"{'Euler series':>18} {'Integral':>18} {'Residual':>14}"
    )
    print("-" * 85)

    for x in x_values:
        b1 = beta_digamma(x)
        b2 = beta_series(x)
        b3 = beta_integral(x)
        residual = beta_recurrence_residual(x)

        print(
            f"{x:6.2f} {b1:18.12f} {b2:18.12f} "
            f"{b3:18.12f} {residual:14.2e}"
        )

    print("\nPOSITIVITY TEST")
    print("-" * 40)

    for x in x_values:
        result = beta_positivity(x)
        print(f"x = {x:5.2f}   beta(x) > 0: {result}")

    print("\nSTRICT MONOTONICITY TEST")
    print("-" * 45)

    for x in x_values:
        derivative = beta_derivative(x)
        print(
            f"x = {x:5.2f}   "
            f"beta'(x) = {derivative:14.8e}   "
            f"Negative: {derivative < 0}"
        )

    print("\nSTRICT CONVEXITY TEST")
    print("-" * 45)

    for x in x_values:
        second_derivative = beta_second_derivative(x)
        print(
            f"x = {x:5.2f}   "
            f"beta''(x) = {second_derivative:14.8e}   "
            f"Positive: {second_derivative > 0}"
        )

    print("\nASYMPTOTIC APPROXIMATION")
    print("=" * 90)

    print(
        f"{'x':>8} {'Exact':>18} {'1 term':>18} "
        f"{'3 terms':>18} {'5 terms':>18}"
    )
    print("-" * 90)

    for x in [5, 10, 20, 50, 100]:
        exact = beta_digamma(x)

        a1 = beta_asymptotic(x, 1)
        a3 = beta_asymptotic(x, 3)
        a5 = beta_asymptotic(x, 5)

        print(
            f"{x:8.1f} {exact:18.12e} "
            f"{a1:18.12e} {a3:18.12e} {a5:18.12e}"
        )

    print("\nTWO-SIDED BOUNDS TEST")
    print("=" * 85)
    print(
        f"{'x':>8} {'Lower bound':>18} "
        f"{'Exact beta':>18} {'Upper bound':>18} {'Verified':>12}"
    )
    print("-" * 85)

    for x in [0.5, 1, 2, 5, 10, 20, 50, 100]:
        lower, upper = beta_first_bounds(x)
        exact = beta_digamma(x)

        verified = lower < exact < upper

        print(
            f"{x:8.2f} {lower:18.12e} "
            f"{exact:18.12e} {upper:18.12e} "
            f"{str(verified):>12}"
        )
    plot_beta_bounds()


if __name__ == "__main__":
    main()
