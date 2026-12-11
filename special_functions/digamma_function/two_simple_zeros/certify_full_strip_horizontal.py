from decimal import Decimal, getcontext
from flint import arb, acb, ctx

ctx.dps = 60
getcontext().prec = 60

N = 2000
LEFT = Decimal("-2")
RIGHT = Decimal("-1")
Y = Decimal("3.1944")

# On the horizontal sides, |Im(z)| = 1.5972 for both digamma arguments.
# For Re(z)>0:
# |psi''(z)| <= 2*(1/|Im(z)|^3 + 1/|Im(z)|^2) < 2.
# In each s-segment, |delta_z| <= (1/N)/4 = 0.000125.
# Hence |R_2| <= 2*|delta_z|^2/2 = 1.5625e-8.
# We use the slightly larger rigorous allowance 1.6e-8.
ERR_REAL = arb("-0.000000016").union(arb("0.000000016"))
ERR_COMPLEX = acb(ERR_REAL, ERR_REAL)

def F_full(s):
    P = s * (s + 1) * (s + 2)
    A = (s + 5) / 2
    B = (s + 4) / 2
    return P * (A.digamma() - B.digamma() - 2 / (s + 3)) + 2 * (s*s + 2*s + 2)

def check_horizontal(name, x_start, x_end, y_value):
    step = (x_end - x_start) / Decimal(N)
    radius = abs(step) / 2
    y_ball = arb(str(y_value))
    certified = 0
    failed = 0
    first_failure = None

    for j in range(N):
        x_mid = x_start + (Decimal(j) + Decimal("0.5")) * step
        x_ball = arb(f"[{x_mid} +/- {radius}]")
        s_box = acb(x_ball, y_ball)
        s_mid = acb(arb(str(x_mid)), y_ball)

        A0 = (s_mid + 5) / 2
        B0 = (s_mid + 4) / 2
        delta = (s_box - s_mid) / 2

        psi_A = A0.digamma() + A0.polygamma(1) * delta + ERR_COMPLEX
        psi_B = B0.digamma() + B0.polygamma(1) * delta + ERR_COMPLEX

        P_box = s_box * (s_box + 1) * (s_box + 2)
        f_box = (
            P_box * (psi_A - psi_B - 2 / (s_box + 3))
            + 2 * (s_box*s_box + 2*s_box + 2)
        )
        f_mid = F_full(s_mid)

        deviation = abs(f_box - f_mid)
        midpoint_modulus = abs(f_mid)

        if deviation < midpoint_modulus:
            certified += 1
        else:
            failed += 1
            if first_failure is None:
                first_failure = (j, x_mid, deviation, midpoint_modulus)

    print(name)
    print("  Certified segments:", certified)
    print("  Failed segments:", failed)
    print("  RESULT:", "PASS" if failed == 0 else "NEEDS REFINEMENT")
    if first_failure is not None:
        j, x_mid, deviation, midpoint_modulus = first_failure
        print("  First failure index:", j)
        print("  Midpoint real part:", x_mid)
        print("  Deviation:", deviation)
        print("  Midpoint modulus:", midpoint_modulus)
    print()

if __name__ == "__main__":
    print("FULL-STRIP HORIZONTAL BOUNDARY CERTIFICATION")
    print("Rectangle: -2 <= Re(s) <= -1, |Im(s)| <= 3.1944")
    print("Subsegments per horizontal side:", N)
    print("Taylor remainder allowance per digamma:", ERR_REAL)
    print()
    check_horizontal("Bottom", LEFT, RIGHT, -Y)
    check_horizontal("Top", RIGHT, LEFT, Y)
