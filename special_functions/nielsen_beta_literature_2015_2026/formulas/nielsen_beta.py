"""
Nielsen's Beta Function
Literature Review Project (2015-2026)

Convention:
    beta(x) = 1/2 * [psi((x+1)/2) - psi(x/2)]

This is the normalization used to convert
Bateman's G-function into Nielsen's beta function.
"""

import mpmath as mp


def nielsen_beta(x, dps=50):
    """
    Compute Nielsen's beta function with arbitrary precision.

    Parameters
    ----------
    x : number
        Positive real argument.
    dps : int
        Decimal precision.

    Returns
    -------
    mp.mpf
        Numerical value of beta(x).
    """
    with mp.workdps(dps):
        x = mp.mpf(x)

        if x <= 0:
            raise ValueError("x must be positive.")

        return (
            mp.digamma((x + 1) / 2)
            - mp.digamma(x / 2)
        ) / 2
