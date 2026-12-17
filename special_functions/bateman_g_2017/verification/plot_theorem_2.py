import numpy as np
import matplotlib.pyplot as plt
import mpmath as mp

mp.mp.dps = 80


def G(x):
    """Bateman's G-function: G(x) = 2 beta(x)."""
    return mp.digamma((x + 1) / 2) - mp.digamma(x / 2)


def M(mu, x):
    """Approximation family from Mahmoud et al. (2017)."""
    return mp.log1p(1 / (x + mu)) + 2 / (x * (x + 1))


def main():
    mus = [
        mp.mpf(1),
        mp.mpf("1.25"),
        mp.mpf("1.5"),
        mp.mpf("1.75"),
        mp.mpf(2),
    ]

    x_values = np.geomspace(1, 1e6, 500)
    ratios = {}
    errors = {}

    for mu in mus:
        ratio_values = []
        error_values = []

        for value in x_values:
            x = mp.mpf(str(value))
            ratio = G(x) / M(mu, x)

            ratio_values.append(float(ratio))
            error_values.append(float(abs(ratio - 1)))

        label = mp.nstr(mu, 4)
        ratios[label] = ratio_values
        errors[label] = error_values

    # Figure 1: Asymptotic ratios
    plt.figure(figsize=(10, 6))

    for label, values in ratios.items():
        plt.semilogx(
            x_values,
            values,
            label=rf'$\mu={label}$',
            linewidth=2
        )

    plt.axhline(
        1,
        linestyle='--',
        linewidth=1.5,
        label=r'$y=1$'
    )

    plt.xlabel(r'$x$')
    plt.ylabel(r'$R_\mu(x)=G(x)/M(\mu,x)$')
    plt.title('2017 Theorem 2: Asymptotic Equivalence')
    plt.grid(True, which='both', alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(
        'special_functions/bateman_g_2017/plots/'
        'theorem_2_asymptotic_ratios.png',
        dpi=300
    )
    plt.close()

    # Figure 2: Absolute errors
    plt.figure(figsize=(10, 6))

    for label, values in errors.items():
        plt.loglog(
            x_values,
            values,
            label=rf'$\mu={label}$',
            linewidth=2
        )

    plt.xlabel(r'$x$')
    plt.ylabel(r'$|R_\mu(x)-1|$')
    plt.title('2017 Theorem 2: Absolute Asymptotic Errors')
    plt.grid(True, which='both', alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(
        'special_functions/bateman_g_2017/plots/'
        'theorem_2_asymptotic_errors.png',
        dpi=300
    )
    plt.close()

    print('PASS: Two graphical files were generated.')
    print('theorem_2_asymptotic_ratios.png')
    print('theorem_2_asymptotic_errors.png')
    print(f'Working precision: {mp.mp.dps} decimal digits')


if __name__ == '__main__':
    main()
