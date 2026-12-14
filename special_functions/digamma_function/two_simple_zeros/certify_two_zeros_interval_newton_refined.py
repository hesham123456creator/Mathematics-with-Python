from flint import arb, acb, ctx

ctx.dps = 80

START_RE = "-1.34651649147586"
START_IM = "1.05516006427817"
R_TEXT = "1e-12"
R = arb(R_TEXT)
SQRT2 = arb(2).sqrt()
ZERO_CENTERED_RADIUS = arb(f"[0 +/- {R_TEXT}]")

def F(s):
    P = s * (s + 1) * (s + 2)
    A = (s + 3) / 2
    B = (s + 2) / 2
    return P * (A.digamma() - B.digamma()) + 2 * (s + 2)

def Fprime(s):
    P = s * (s + 1) * (s + 2)
    Pprime = 3 * s * s + 6 * s + 2
    A = (s + 3) / 2
    B = (s + 2) / 2
    G = A.digamma() - B.digamma()
    Gprime = (A.polygamma(1) - B.polygamma(1)) / 2
    return Pprime * G + P * Gprime + 2

def refine_to_ball(start_im):
    z = acb(arb(START_RE), arb(start_im))
    for _ in range(30):
        fz = F(z)
        fpz = Fprime(z)
        if fpz.contains(0):
            raise RuntimeError("Newton derivative enclosure contains zero.")
        z = z - fz / fpz
    return z

def certify_root(label, start_im):
    # First obtain a high-precision numerical candidate using
    # Arb arithmetic. This candidate is used only to select
    # the center of the subsequent rigorous certificate.
    z_ball = refine_to_ball(start_im)

    # Choose an exact dyadic/rational point from the midpoint of that
    # enclosure. All subsequent interval calculations are centered there.
    c = acb(z_ball.real.mid(), z_ball.imag.mid())

    # Closed rectangular domain |Re(z-c)|<=R, |Im(z-c)|<=R.
    box = acb(c.real + ZERO_CENTERED_RADIUS,
              c.imag + ZERO_CENTERED_RADIUS)

    # Use a fixed exact preconditioner d, chosen as the midpoint of the
    # rigorous enclosure of F'(c). This makes T(z)=z-F(z)/d a fixed map.
    fp_center_ball = Fprime(c)
    d = acb(fp_center_ball.real.mid(), fp_center_ball.imag.mid())
    if d.contains(0):
        raise RuntimeError("Chosen preconditioner d is not certified nonzero.")

    f_center = F(c)
    fp_box = Fprime(box)

    # On the whole box, |T'(z)| = |1-F'(z)/d| <= Q.
    Q = abs(1 - fp_box / d)
    center_step = abs(f_center / d)

    # Bound the actual coordinate displacements of the Arb box from c.
    # Arb addition may enlarge the represented radii slightly through
    # outward rounding, so do not replace these by the nominal R.
    dx = abs(box.real.mid() - c.real)
    dy = abs(box.imag.mid() - c.imag)
    rx = dx + box.real.rad()
    ry = dy + box.imag.rad()
    mx = box.real.rad() - dx
    my = box.imag.rad() - dy
    rho = (rx * rx + ry * ry).sqrt()

    # Correct self-map estimate for every point in the actual Arb box.
    image_bound = center_step + Q * rho

    print(label)
    print("  Newton-refined enclosure:")
    print("   ", z_ball)
    print("  Exact center used for the certificate:")
    print("   ", c)
    print("  |F(center)| enclosure:")
    print("   ", abs(f_center))
    print("  Fixed preconditioner d:")
    print("   ", d)
    print("  Contraction factor Q:")
    print("   ", Q)
    print("  Distance bound from center to box:")
    print("   ", rho)
    print("  Bound for |T(z)-center| on the box:")
    print("   ", image_bound)
    print("  Maximum real displacement:")
    print("   ", rx)
    print("  Maximum imaginary displacement:")
    print("   ", ry)
    print("  Minimum real inward margin:")
    print("   ", mx)
    print("  Minimum imaginary inward margin:")
    print("   ", my)
    q_ok = Q < arb(1)
    map_ok = image_bound < min(mx, my)
    print("  Q < 1:", q_ok)
    print("  Self-map condition:", map_ok)

    passed = q_ok and map_ok
    print("  RESULT:", "PASS" if passed else "NOT CERTIFIED")
    print()
    return passed

if __name__ == "__main__":
    print("INTERVAL NEWTON / BANACH CERTIFICATION")
    print("Working precision:", ctx.dps, "decimal digits")
    print("Rectangular box coordinate half-width:", R)
    print()

    upper_ok = certify_root("Upper-half-plane candidate", START_IM)
    lower_ok = certify_root("Lower-half-plane candidate", "-" + START_IM)

    print("OVERALL:", "PASS" if upper_ok and lower_ok else "NOT CERTIFIED")
    if upper_ok and lower_ok:
        print("Each box contains exactly one zero of F, hence of D.")
        print("The contraction certificate also proves each zero is simple.")
