import sympy as sp
import mpmath as mp


def symbolic_verification():
    x, t = sp.symbols("x t", real=True)

    kernel = sp.tanh(t / 2) - sp.sin(t / sp.sqrt(2)) / sp.sqrt(2)
    difference = sp.tanh(x) - sp.sin(sp.sqrt(2) * x) / sp.sqrt(2)

    identity_check = sp.simplify(kernel.subs(t, 2 * x) - difference)
    origin_check = sp.simplify(difference.subs(x, 0))

    print("SYMBOLIC VERIFICATION")
    print("---------------------")
    print(f"Substitution identity: {'PASS' if identity_check == 0 else 'FAIL'}")
    print(f"Equality at x = 0:     {'PASS' if origin_check == 0 else 'FAIL'}")

    return identity_check == 0 and origin_check == 0


def numerical_verification():
    mp.mp.dps = 80

    def difference(x):
        return mp.tanh(x) - mp.sin(mp.sqrt(2) * x) / mp.sqrt(2)

    test_points = [
        mp.mpf("0.001"),
        mp.mpf("0.01"),
        mp.mpf("0.1"),
        mp.mpf("0.5"),
        mp.mpf("1"),
        mp.mpf("1.5"),
        mp.mpf("2"),
        mp.mpf("3"),
        mp.mpf("5"),
        mp.mpf("10"),
    ]

    print("\nHIGH-PRECISION NUMERICAL VERIFICATION")
    print("-------------------------------------")
    print(f"Working precision: {mp.mp.dps} decimal digits")
    print(f"{'x':>12} {'D(x)':>30} {'Status':>10}")

    all_passed = True

    for x in test_points:
        value = difference(x)
        passed = value > 0
        all_passed = all_passed and passed

        print(f"{mp.nstr(x, 8):>12} {mp.nstr(value, 20):>30} "
              f"{'PASS' if passed else 'FAIL':>10}")

    print("\nFINAL RESULT")
    print("------------")
    print("PASS: All selected positive-point tests." if all_passed
          else "FAIL: At least one numerical test failed.")

    return all_passed


if __name__ == "__main__":
    symbolic_ok = symbolic_verification()
    numerical_ok = numerical_verification()

    print("\nOVERALL:", "PASS" if symbolic_ok and numerical_ok else "FAIL")
