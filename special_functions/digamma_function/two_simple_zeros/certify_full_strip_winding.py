from decimal import Decimal, getcontext
from flint import arb, acb, ctx

ctx.dps = 60
getcontext().prec = 60

LEFT = Decimal("-2")
RIGHT = Decimal("-1")
Y = Decimal("3.1944")
N_HORIZONTAL = 2000
N_VERTICAL = 2000

def F_full(s):
    P = s * (s + 1) * (s + 2)
    A = (s + 5) / 2
    B = (s + 4) / 2
    return P * (A.digamma() - B.digamma() - 2 / (s + 3)) + 2 * (s*s + 2*s + 2)

def point(x, y):
    return F_full(acb(arb(str(x)), arb(str(y))))

def contour_vertices():
    # Counterclockwise orientation.
    dx = (RIGHT - LEFT) / Decimal(N_HORIZONTAL)
    for j in range(N_HORIZONTAL):
        yield point(LEFT + Decimal(j) * dx, -Y)

    dy = (2 * Y) / Decimal(N_VERTICAL)
    for j in range(N_VERTICAL):
        yield point(RIGHT, -Y + Decimal(j) * dy)

    for j in range(N_HORIZONTAL):
        yield point(RIGHT - Decimal(j) * dx, Y)

    for j in range(N_VERTICAL):
        yield point(LEFT, Y - Decimal(j) * dy)

def main():
    print("FULL-STRIP POLYGON WINDING CERTIFICATION")
    print("Rectangle: -2 <= Re(s) <= -1, |Im(s)| <= 3.1944")
    print("Horizontal edges per side:", N_HORIZONTAL)
    print("Vertical edges per side:", N_VERTICAL)
    print("Total polygon edges:", 2*N_HORIZONTAL + 2*N_VERTICAL)
    print("Evaluating full-strip representation of F(s)...")
    print()

    vertices = list(contour_vertices())
    print("Vertices evaluated:", len(vertices))

    total_argument = arb(0)
    min_ratio_real = None

    for j in range(len(vertices)):
        z0 = vertices[j]
        z1 = vertices[(j + 1) % len(vertices)]
        ratio = z1 / z0

        if not (ratio.real > 0):
            raise RuntimeError(
                f"Edge {j}: Re(z_next/z_current) is not certified positive: "
                f"{ratio.real}"
            )

        if min_ratio_real is None or ratio.real < min_ratio_real:
            min_ratio_real = ratio.real

        total_argument += ratio.arg()

        if (j + 1) % 2000 == 0:
            print("  Processed edges:", j + 1)

    winding = total_argument / (2 * arb.pi())

    print()
    print("Total argument-change enclosure:")
    print(total_argument)
    print()
    print("Winding-number enclosure:")
    print(winding)
    print()
    print("Smallest certified lower bound for Re(z_next/z_current):")
    print(min_ratio_real)
    print()

    if winding > arb("1.5") and winding < arb("2.5"):
        print("RESULT: PASS")
        print("The polygon winding number is rigorously certified as 2.")
    else:
        print("RESULT: NOT CERTIFIED")
        print("The winding number is not enclosed in (1.5, 2.5).")

if __name__ == "__main__":
    main()
