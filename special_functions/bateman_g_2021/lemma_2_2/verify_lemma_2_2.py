from pathlib import Path

import sympy as sp
import matplotlib.pyplot as plt


# ------------------------------------------------------------
# Lemma 2.2: Numerical verification
# ------------------------------------------------------------

OUTPUT_DIR = Path(__file__).resolve().parent
PI = sp.pi

V_VALUES = list(range(2, 31))

lower_gaps = []
upper_gaps = []
normalized_ratios = []

print("=" * 65)
print("LEMMA 2.2 — NUMERICAL VERIFICATION")
print("=" * 65)

for v in V_VALUES:
    B2v = abs(sp.bernoulli(2 * v))
    B2v2 = abs(sp.bernoulli(2 * v + 2))

    A = sp.Rational(
        2 ** (2 * v + 2) - 1,
        2 ** (2 * v) - 1
    )

    R = sp.Rational((2 * v + 1) * (2 * v + 2)) * B2v / B2v2

    lower_gap = sp.N(R - A * PI**2, 50)
    upper_gap = sp.N(A * (PI**2 + 1) - R, 50)
    normalized_ratio = sp.N(R / A, 50)

    assert lower_gap > 0, f"Lower inequality failed at v={v}"
    assert upper_gap > 0, f"Upper inequality failed at v={v}"

    lower_gaps.append(float(lower_gap))
    upper_gaps.append(float(upper_gap))
    normalized_ratios.append(float(normalized_ratio))

    print(
        f"v={v:2d} | "
        f"Lower gap={lower_gap} | "
        f"Upper gap={upper_gap}"
    )

print("\nRESULT: PASS")
print("Both inequalities hold for every tested integer v=2,...,30.")


# ------------------------------------------------------------
# Auxiliary polynomial verification
# ------------------------------------------------------------

x = sp.symbols("x", real=True)

f = 8 * x**2 - (9 + 3 * PI**2) * x + 1

alpha = (
    9 + 3 * PI**2
    + sp.sqrt(49 + 54 * PI**2 + 9 * PI**4)
) / 16

print("\nAUXILIARY POLYNOMIAL")
print("alpha =", sp.N(alpha, 20))
print("f(8)  =", sp.N(f.subs(x, 8), 20))
print("f'(8) =", sp.N(sp.diff(f, x).subs(x, 8), 20))

assert sp.N(alpha, 50) < 8
assert sp.N(f.subs(x, 8), 50) > 0
assert sp.N(sp.diff(f, x).subs(x, 8), 50) > 0

print("Polynomial checks: PASS")


# ------------------------------------------------------------
# Figure 1: Normalized ratio and theoretical bounds
# ------------------------------------------------------------

plt.figure(figsize=(9, 6))

plt.plot(
    V_VALUES,
    normalized_ratios,
    marker="o",
    markersize=4,
    label=r"$R_v/A_v$"
)

plt.axhline(
    float(sp.pi**2),
    linestyle="--",
    label=r"Lower bound $\pi^2$"
)

plt.axhline(
    float(sp.pi**2 + 1),
    linestyle=":",
    label=r"Upper bound $\pi^2+1$"
)

plt.xlabel(r"$v$")
plt.ylabel(r"$R_v/A_v$")
plt.title("Lemma 2.2: Normalized Bernoulli Ratio")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()

figure1 = OUTPUT_DIR / "lemma_2_2_normalized_ratio.png"
plt.savefig(figure1, dpi=300)
plt.close()


# ------------------------------------------------------------
# Figure 2: Lower and upper gaps
# ------------------------------------------------------------

plt.figure(figsize=(9, 6))

plt.semilogy(
    V_VALUES,
    lower_gaps,
    marker="o",
    markersize=4,
    label="Lower gap"
)

plt.semilogy(
    V_VALUES,
    upper_gaps,
    marker="s",
    markersize=4,
    label="Upper gap"
)

plt.xlabel(r"$v$")
plt.ylabel("Gap (logarithmic scale)")
plt.title("Lemma 2.2: Lower and Upper Inequality Gaps")
plt.grid(True, which="both", alpha=0.3)
plt.legend()
plt.tight_layout()

figure2 = OUTPUT_DIR / "lemma_2_2_inequality_gaps.png"
plt.savefig(figure2, dpi=300)
plt.close()


print("\nFigures saved:")
print(figure1)
print(figure2)
print("\nLEMMA 2.2 VERIFICATION COMPLETED SUCCESSFULLY.")
