
from pathlib import Path

import mpmath as mp
import numpy as np
import matplotlib.pyplot as plt
from scipy.special import digamma


# ============================================================
# Hegazy et al. (2019), Lemma 4.5
# High-precision numerical verification
# ============================================================

mp.mp.dps = 80

OUT = Path(__file__).resolve().parent

RESULTS_FILE = OUT / "lemma_4_5_verification_results.txt"
BOUNDS_PLOT = OUT / "lemma_4_5_bounds.png"
MARGINS_PLOT = OUT / "lemma_4_5_margins.png"


# ------------------------------------------------------------
# 1. Constants and functions
# ------------------------------------------------------------

A = mp.mpf(4) / 3
B = mp.mpf(48) / (mp.exp(4) - 16)

def G(t):
    return (
        mp.digamma((t + 1) / 2)
        - mp.digamma(t / 2)
    )


def Gprime(t):
    return (
        mp.polygamma(1, (t + 1) / 2)
        - mp.polygamma(1, t / 2)
    ) / 2


def lower_log(t):
    return mp.log(
        1 + (2*t + 3) / (t**2 + 2*t + A)
    ) / 2


def upper_log(t):
    return mp.log(
        1 + (2*t + 3) / (t**2 + 2*t + B)
    ) / 2


def lower_bound(t):
    return lower_log(t) + 2 / (t * (t + 1))


def upper_bound(t):
    return upper_log(t) + 2 / (t * (t + 1))


# ------------------------------------------------------------
# 2. Auxiliary functions F and S
# ------------------------------------------------------------

def F(t):
    return G(t + 2) - lower_log(t)


def S(t):
    return G(t + 2) - upper_log(t)


# ------------------------------------------------------------
# 3. Polynomial W from the original paper
# ------------------------------------------------------------

e = mp.exp(1)
e4 = e**4

coefficients = [
    (
        21233664
        - 6856704*e4
        + 720576*e4**2
        - 28944*e4**3
        + 324*e4**4
    ),
    (
        100270080
        - 26173440*e4
        + 2361600*e4**2
        - 84240*e4**3
        + 900*e4**4
    ),
    (
        152764416
        - 35570688*e4
        + 2920320*e4**2
        - 96948*e4**3
        + 1005*e4**4
    ),
    (
        106332160
        - 23142400*e4
        + 1795200*e4**2
        - 57040*e4**3
        + 580*e4**4
    ),
    (
        37257216
        - 7818240*e4
        + 587520*e4**2
        - 18204*e4**3
        + 183*e4**4
    ),
    (
        6389760
        - 1320960*e4
        + 97920*e4**2
        - 3000*e4**3
        + 30*e4**4
    ),
    (
        425984
        - 88064*e4
        + 6528*e4**2
        - 200*e4**3
        + 2*e4**4
    ),
]


def W(t):
    return sum(
        coefficients[k] * t**k
        for k in range(7)
    )


def Wprime(t):
    return sum(
        k * coefficients[k] * t**(k - 1)
        for k in range(1, 7)
    )


def Wsecond(t):
    return sum(
        k * (k - 1) * coefficients[k] * t**(k - 2)
        for k in range(2, 7)
    )


# ------------------------------------------------------------
# 4. Verify convexity and locate the threshold
# ------------------------------------------------------------

# W'' has positive coefficients if c_2,...,c_6 > 0.
positive_second_coefficients = all(
    coefficients[k] > 0 for k in range(2, 7)
)

assert positive_second_coefficients

# The paper uses W(0.1)<0 and W'(0.1)>0.
w0 = W(mp.mpf("0"))
w01 = W(mp.mpf("0.1"))
wp01 = Wprime(mp.mpf("0.1"))

assert w0 < 0
assert w01 < 0
assert wp01 > 0

# W is strictly convex, so W' is strictly increasing.
# Since W'(0.1)>0, W is strictly increasing for x>0.1.
# Together with W(0)<0 and W(0.1)<0, this gives
# exactly one positive zero.

x_delta = mp.findroot(
    W,
    (mp.mpf("0.575"), mp.mpf("0.577"))
)

assert mp.mpf("0.575") < x_delta < mp.mpf("0.577")
assert abs(W(x_delta)) < mp.mpf("1e-65")
assert Wprime(x_delta) > 0


# ------------------------------------------------------------
# 5. Check the functional equation
# ------------------------------------------------------------

functional_errors = []

for t in [
    mp.mpf("0.01"),
    mp.mpf("0.1"),
    mp.mpf("0.5"),
    mp.mpf("1"),
    mp.mpf("2"),
    mp.mpf("5"),
    mp.mpf("10"),
]:
    error = abs(
        G(t) - G(t + 2) - 2/(t*(t + 1))
    )
    functional_errors.append(error)

max_functional_error = max(functional_errors)

assert max_functional_error < mp.mpf("1e-70")


# ------------------------------------------------------------
# 6. Check the lower-bound shift identity
# ------------------------------------------------------------

# The paper's expression for F'(x+2)-F'(x).
def lower_shift_formula(t):
    numerator = (
        32*(5 + 2*t)
        * (
            1057 + 1680*t + 1011*t**2
            + 270*t**3 + 27*t**4
        )
    )

    denominator = (
        (t + 2)**2
        * (t + 3)**2
        * (4 + 6*t + 3*t**2)
        * (13 + 12*t + 3*t**2)
        * (28 + 18*t + 3*t**2)
        * (49 + 24*t + 3*t**2)
    )

    return numerator / denominator


lower_identity_errors = []

for t in [
    mp.mpf("0.1"),
    mp.mpf("0.5"),
    mp.mpf("1"),
    mp.mpf("2"),
    mp.mpf("5"),
]:
    numerical = mp.diff(F, t + 2) - mp.diff(F, t)
    formula = lower_shift_formula(t)

    lower_identity_errors.append(abs(numerical - formula))

max_lower_identity_error = max(lower_identity_errors)


# ------------------------------------------------------------
# 7. Check the upper-bound shift identity
# ------------------------------------------------------------

def upper_shift_formula(t):
    D = (
        (
            (t + 2)**2 + 2*(t + 2) + B
        )
        *
        (
            (t + 2)**2 + 4*(t + 2)
            + 3*e4/(e4 - 16)
        )
    )

    denominator = (
        (e4 - 16)**4
        * (t + 2)**2
        * (t + 3)**2
        * (t**2 + 2*t + B)
        * (t**2 + 4*t + 3*e4/(e4 - 16))
        * D
    )

    return -8*(5 + 2*t)*W(t) / denominator


upper_identity_errors = []

for t in [
    mp.mpf("0.1"),
    mp.mpf("0.5"),
    mp.mpf("1"),
    mp.mpf("2"),
    mp.mpf("5"),
]:
    numerical = mp.diff(S, t + 2) - mp.diff(S, t)
    formula = upper_shift_formula(t)

    upper_identity_errors.append(abs(numerical - formula))

max_upper_identity_error = max(upper_identity_errors)


# ------------------------------------------------------------
# 8. High-precision inequality checks
# ------------------------------------------------------------

lower_points = [
    mp.mpf("0.000001"),
    mp.mpf("0.0001"),
    mp.mpf("0.001"),
    mp.mpf("0.01"),
    mp.mpf("0.1"),
    mp.mpf("0.5"),
    mp.mpf("1"),
    mp.mpf("2"),
    mp.mpf("5"),
    mp.mpf("10"),
    mp.mpf("100"),
    mp.mpf("1000"),
]

upper_points = [
    x_delta + mp.mpf("0.000001"),
    mp.mpf("0.6"),
    mp.mpf("0.7"),
    mp.mpf("1"),
    mp.mpf("2"),
    mp.mpf("5"),
    mp.mpf("10"),
    mp.mpf("100"),
    mp.mpf("1000"),
]

lower_margins = []
upper_margins = []

for t in lower_points:
    margin = G(t) - lower_bound(t)
    lower_margins.append((t, margin))
    assert margin > 0

for t in upper_points:
    margin = upper_bound(t) - G(t)
    upper_margins.append((t, margin))
    assert margin > 0


# ------------------------------------------------------------
# 9. Numerical plots
# ------------------------------------------------------------

x_lower = np.geomspace(1e-4, 100, 700)
x_upper = np.linspace(float(x_delta) + 0.002, 100, 700)

g_lower = np.array([float(G(mp.mpf(str(x)))) for x in x_lower])
lb = np.array([
    float(lower_bound(mp.mpf(str(x)))) for x in x_lower
])

g_upper = np.array([float(G(mp.mpf(str(x)))) for x in x_upper])
ub = np.array([
    float(upper_bound(mp.mpf(str(x)))) for x in x_upper
])

plt.figure(figsize=(9, 6))
plt.plot(x_lower, g_lower, label="G(x)")
plt.plot(x_lower, lb, "--", label="Lower bound")
plt.plot(x_upper, ub, "--", label="Upper bound")
plt.axvline(
    float(x_delta),
    linestyle=":",
    label="x_delta"
)
plt.xscale("log")
plt.xlabel("x")
plt.ylabel("Value")
plt.title("Hegazy et al. (2019), Lemma 4.5")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig(BOUNDS_PLOT, dpi=300)
plt.close()


lower_margin_plot = g_lower - lb
upper_margin_plot = ub - g_upper

plt.figure(figsize=(9, 6))
plt.plot(
    x_lower,
    lower_margin_plot,
    label="G(x) - lower bound"
)
plt.plot(
    x_upper,
    upper_margin_plot,
    label="Upper bound - G(x)"
)
plt.xscale("log")
plt.yscale("log")
plt.xlabel("x")
plt.ylabel("Positive margin")
plt.title("Lemma 4.5: inequality margins")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig(MARGINS_PLOT, dpi=300)
plt.close()


# ------------------------------------------------------------
# 10. Save verification report
# ------------------------------------------------------------

lines = [
    "HEGAZY ET AL. (2019), LEMMA 4.5",
    "NUMERICAL VERIFICATION REPORT",
    "=" * 65,
    "",
    f"Precision: {mp.mp.dps} decimal digits",
    "",
    "Constants:",
    f"  A = 4/3",
    f"  B = {mp.nstr(B, 50)}",
    "",
    "Threshold:",
    f"  x_delta = {mp.nstr(x_delta, 50)}",
    f"  W(x_delta) = {mp.nstr(W(x_delta), 10)}",
    "",
    "Polynomial checks:",
    f"  W(0) = {mp.nstr(w0, 20)}",
    f"  W(0.1) = {mp.nstr(w01, 20)}",
    f"  W'(0.1) = {mp.nstr(wp01, 20)}",
    f"  W'' positive coefficients: {positive_second_coefficients}",
    "",
    "Functional equation:",
    f"  Maximum error = {mp.nstr(max_functional_error, 10)}",
    "",
    "Lower shift identity:",
    f"  Maximum error = {mp.nstr(max_lower_identity_error, 10)}",
    "",
    "Upper shift identity:",
    f"  Maximum error = {mp.nstr(max_upper_identity_error, 10)}",
    "",
    "Lower inequality:",
    "  PASS at all selected positive test points.",
    "",
]

for t, margin in lower_margins:
    lines.append(
        f"  x={mp.nstr(t, 10)}: "
        f"margin={mp.nstr(margin, 15)}"
    )

lines.extend([
    "",
    "Upper inequality:",
    "  PASS at all selected points x > x_delta.",
    "",
])

for t, margin in upper_margins:
    lines.append(
        f"  x={mp.nstr(t, 10)}: "
        f"margin={mp.nstr(margin, 15)}"
    )

lines.extend([
    "",
    "IMPORTANT:",
    "The numerical checks support the inequalities.",
    "The analytical proof uses the shift identities and",
    "the convexity/monotonicity arguments in the source.",
    "The test grid is not an interval-arithmetic proof",
    "over the full continuous domains.",
    "",
    "Generated plots:",
    f"  {BOUNDS_PLOT.name}",
    f"  {MARGINS_PLOT.name}",
])

RESULTS_FILE.write_text(
    "\n".join(lines) + "\n",
    encoding="utf-8"
)

print("\n".join(lines))
print("\nVerification files saved successfully.")
