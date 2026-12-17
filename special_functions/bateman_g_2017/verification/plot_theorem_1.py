import numpy as np
import matplotlib.pyplot as plt
import mpmath as mp
from scipy.special import digamma

mp.mp.dps = 80


def G(x):
    """Bateman's G-function: G(x) = 2 beta(x)."""
    return digamma((x + 1) / 2) - digamma(x / 2)


def M(mu, x):
    """Approximation family from Mahmoud et al. (2017)."""
    return np.log1p(1 / (x + mu)) + 2 / (x * (x + 1))


def mu_parameter(x):
    """Unique parameter obtained from the recurrence for G."""
    return 1 / np.expm1(G(x + 2)) - x


def mp_G(x):
    return mp.digamma((x + 1) / 2) - mp.digamma(x / 2)


def mp_M(mu, x):
    return mp.log1p(1 / (x + mu)) + 2 / (x * (x + 1))


def main():
    x = np.linspace(0.1, 20, 2000)

    gx = G(x)
    mu = mu_parameter(x)
    approximation = M(mu, x)

    # Figure 1: G(x) and the parameterized approximation
    plt.figure(figsize=(10, 6))
    plt.plot(x, gx, label=r'$G(x)=2\beta(x)$', linewidth=2.5)
    plt.plot(
        x, approximation, '--',
        label=r'$M(\mu(x),x)$', linewidth=2
    )
    plt.xlabel(r'$x$')
    plt.ylabel('Function values')
    plt.title('2017 Theorem 1: Exact Parameterized Approximation')
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(
        'special_functions/bateman_g_2017/plots/'
        'theorem_1_approximation.png',
        dpi=300
    )
    plt.close()

    # Figure 2: Strict endpoint gaps, computed at 80-digit precision
    x_mp = [
        mp.mpf(str(v))
        for v in np.geomspace(0.1, 20, 500)
    ]

    lower_gaps = []
    upper_gaps = []

    for z in x_mp:
        gz = mp_G(z)
        lower_gaps.append(float(gz - mp_M(2, z)))
        upper_gaps.append(float(mp_M(1, z) - gz))

    x_gaps = np.array([float(z) for z in x_mp])

    plt.figure(figsize=(10, 6))
    plt.loglog(
        x_gaps, lower_gaps,
        label=r'$G(x)-M(2,x)$', linewidth=2
    )
    plt.loglog(
        x_gaps, upper_gaps,
        label=r'$M(1,x)-G(x)$', linewidth=2
    )
    plt.xlabel(r'$x$')
    plt.ylabel('Positive endpoint gap (log scale)')
    plt.title('2017 Theorem 1: Strict Endpoint Inequalities')
    plt.grid(True, which='both', alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(
        'special_functions/bateman_g_2017/plots/'
        'theorem_1_endpoint_gaps.png',
        dpi=300
    )
    plt.close()

    # Figure 3: Parameter profile and its bounds
    plt.figure(figsize=(10, 6))
    plt.plot(x, mu, label=r'$\mu(x)$', linewidth=2.5)
    plt.axhline(1, linestyle='--', label=r'Lower bound: $\mu=1$')
    plt.axhline(2, linestyle='--', label=r'Upper bound: $\mu=2$')
    plt.xlabel(r'$x$')
    plt.ylabel(r'$\mu(x)$')
    plt.title('2017 Theorem 1: Parameter Profile')
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(
        'special_functions/bateman_g_2017/plots/'
        'theorem_1_parameter.png',
        dpi=300
    )
    plt.close()

    print('PASS: Three graphical files were generated.')
    print('theorem_1_approximation.png')
    print('theorem_1_endpoint_gaps.png')
    print('theorem_1_parameter.png')
    print(f'Endpoint gaps computed with {mp.mp.dps}-digit precision.')


if __name__ == '__main__':
    main()
