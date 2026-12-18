import sympy as sp

t, h = sp.symbols("t h", positive=True)

rho = (
    2 * (sp.exp(2*t) - sp.exp((2-h)*t))
    - h * (sp.exp(2*t) - 1)
    - h * (2-h) * (sp.exp(2*t) - 1) * t / 2
)

Q = 2 - h + sp.exp(h*t) * (h - 2 + h*t)

rho_second = sp.diff(rho, t, 2)
expected = 2 * (h - 2) * sp.exp((2-h)*t) * Q

Q_first = sp.diff(Q, t)
expected_Q_first = h * sp.exp(h*t) * (h - 1 + h*t)

checks = {
    "rho(0) = 0": sp.simplify(rho.subs(t, 0)) == 0,
    "rho'(0) = 0": sp.simplify(sp.diff(rho, t).subs(t, 0)) == 0,
    "rho'' identity": sp.simplify(rho_second - expected) == 0,
    "Q' identity": sp.simplify(Q_first - expected_Q_first) == 0,
}

print("=" * 65)
print("THEOREM 1 — SYMBOLIC VERIFICATION")
print("=" * 65)

for name, passed in checks.items():
    print(f"{name}: {'PASS' if passed else 'FAIL'}")

if not all(checks.values()):
    raise AssertionError("A symbolic verification failed.")

print("\nALL SYMBOLIC CHECKS: PASS")
