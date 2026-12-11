from decimal import Decimal, getcontext
from flint import arb, acb, ctx

ctx.dps = 60
getcontext().prec = 60

N = 2000
LEFT = Decimal("-2")
RIGHT = Decimal("-1")
Y = Decimal("3.1944")

# On the vertical sides, the shifted digamma arguments have real parts
# x >= 1. For Re(z)=x>0:
# |psi''(z)| <= 2*sum_{n>=0}(x+n)^(-3)
#             <= 2*(x^(-3) + 1/(2*x^2)) <= 3.
# A vertical s-segment has length 2Y/N. For z=(s+constant)/2,
# |delta_z| <= Y/(2N) = 0.0007986.
# Thus |R_2| <= 3*|delta_z|^2/2 < 9.57e-7.
# We use the conservative allowance 1.0e-6 for each digamma.
ERR_REAL = arb("-0.000001").union(arb("0.000001"))
ERR_COMPLEX = acb(ERR_REAL, ERR_REAL)

def F_full(s):
    P = s * (s + 1) * (s + 2)
    A = (s + 5) / 2
    B = (s + 4) / 2
    return P * (A.digamma() - B.digamma() - 2 / (s + 3)) + 2 * (s*s + 2*s + 2)

def check_vertical(name, x_value, y_start, y_end):
    step = (y_end - y_start) / Decimal(N)
    radius = abs(step) / 2
    x_ball = arb(str(x_value))
    certified = 0
    failed = 0
    first_failure = None

    for j in range(N):
        y_mid = y_start + (Decimal(j) + Decimal("0.5")) * step
        y_ball = arb(f"[{y_mid} +/- {radius}]")
        s_box = acb(x_ball, y_ball)
        s_mid = acb(x_ball, arb(str(y_mid)))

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
                first_failure = (j, y_mid, deviation, midpoint_modulus)

    print(name)
    print("  Certified segments:", certified)
    print("  Failed segments:", failed)
    print("  RESULT:", "PASS" if failed == 0 else "NEEDS REFINEMENT")
    if first_failure is not None:
        j, y_mid, deviation, midpoint_modulus = first_failure
        print("  First failure index:", j)
        print("  Midpoint imaginary part:", y_mid)
        print("  Deviation:", deviation)
        print("  Midpoint modulus:", midpoint_modulus)
    print()

if __name__ == "__main__":
    print("FULL-STRIP VERTICAL BOUNDARY CERTIFICATION")
    print("Rectangle: -2 <= Re(s) <= -1, |Im(s)| <= 3.1944")
    print("Subsegments per vertical side:", N)
    print("Taylor remainder allowance per digamma:", ERR_REAL)
    print("Uniform bound used for |psi''|:", 3)
    print()
    check_vertical("Right side (Re s = -1)", RIGHT, -Y, Y)
    check_vertical("Left side (Re s = -2)", LEFT, Y, -Y)
