# Nantomah (2019) — Theorem 2.12

## Reference

K. Nantomah (2019), “New Inequalities for Nielsen's Beta Function,”
*Communications in Mathematics and Applications*, 10(4), 773–781.

DOI: https://doi.org/10.26713/cma.v10i4.1233

## 1. Theorem statement

For every \(x>0\), Nantomah's Theorem 2.12 states that

\[
\boxed{
\exp\left(\beta\left(x+\frac12\right)\right)
\leq
\frac{
\Gamma\left(\frac{x}{2}\right)
\Gamma\left(\frac{x}{2}+1\right)}
{\Gamma^2\left(\frac{x}{2}+\frac12\right)}
\leq
\exp\left(\frac1{2x}\right).
}
\]

Here, \(\beta\) denotes the Nielsen beta function.

Our analytical proof establishes the stronger strict inequalities:

\[
\boxed{
\exp\left(\beta\left(x+\frac12\right)\right)
<
\frac{
\Gamma\left(\frac{x}{2}\right)
\Gamma\left(\frac{x}{2}+1\right)}
{\Gamma^2\left(\frac{x}{2}+\frac12\right)}
<
\exp\left(\frac1{2x}\right).
}
\]

## 2. Analytical proof

The proof uses the integral representation

\[
\beta(x)=
\int_0^\infty\frac{e^{-xt}}{1+e^{-t}}\,dt
\]

and the recurrence relation

\[
\beta(x+1)=\frac1x-\beta(x).
\]

Differentiation under the integral sign gives

\[
\beta''(x)=
\int_0^\infty
\frac{t^2e^{-xt}}{1+e^{-t}}\,dt>0.
\]

Therefore, \(\beta\) is strictly convex.

Applying the strict Hermite–Hadamard inequality on \([x,x+1]\),

\[
\beta\left(x+\frac12\right)
<
\int_x^{x+1}\beta(t)\,dt
<
\frac{\beta(x)+\beta(x+1)}2.
\]

The recurrence relation gives

\[
\frac{\beta(x)+\beta(x+1)}2=\frac1{2x}.
\]

Furthermore, integration of the digamma representation yields

\[
\int_x^{x+1}\beta(t)\,dt
=
\ln\left[
\frac{
\Gamma\left(\frac{x}{2}\right)
\Gamma\left(\frac{x}{2}+1\right)}
{\Gamma^2\left(\frac{x}{2}+\frac12\right)}
\right].
\]

Combining these identities and exponentiating proves the strict
inequalities.

The complete derivation is available in
`proof_theorem_2_12.md`.

## 3. Numerical verification

The script `verify_theorem_2_12.py` uses `mpmath` with 80 decimal
digits of working precision.

Verification settings:

- Number of test points: 1000.
- Test interval: \([10^{-8},10^8]\).
- Points: logarithmically spaced.
- Both strict inequalities checked independently.

### Results

| Quantity | Minimum margin |
|---|---:|
| Lower inequality | \(4.1666666875\times10^{-26}\) |
| Upper inequality | \(8.333333375\times10^{-26}\) |

Both minimum margins are positive.

**Numerical result: PASS**

The numerical verification supports the analytical proof but does
not replace it.

## 4. Graphical illustrations

### 4.1 Gamma ratio and its bounds

![Theorem 2.12 Gamma ratio bounds](theorem_2_12_bounds.png)

The graph displays the logarithm of the Gamma-function ratio and
the two logarithmic bounds.

### 4.2 Strict inequality margins

![Theorem 2.12 strict margins](theorem_2_12_margins.png)

Both margin curves remain positive over the displayed interval,
illustrating the strict inequalities.

## 5. Files

- `README.md` — project overview and results.
- `proof_theorem_2_12.md` — complete analytical proof.
- `verify_theorem_2_12.py` — high-precision numerical verification.
- `plot_theorem_2_12.py` — plotting script.
- `theorem_2_12_bounds.png` — Gamma ratio and bounds.
- `theorem_2_12_margins.png` — strict inequality margins.

## 6. Conclusion

Theorem 2.12 has been analytically proved and numerically verified.

The strict convexity of the Nielsen beta function strengthens the
non-strict inequalities stated in the original paper to strict
inequalities for every \(x>0\).
