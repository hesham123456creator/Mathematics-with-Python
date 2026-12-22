# Nantomah (2019) — Theorem 2.10

## Reference

K. Nantomah (2019), “New Inequalities for Nielsen's Beta Function,”
*Communications in Mathematics and Applications*, 10(4), 773–781.

DOI: https://doi.org/10.26713/cma.v10i4.1233

## Theorem 2.10

For every \(x>0\), the Nielsen beta function satisfies the two pairs
of strict inequalities:

### Inequality (15)

\[
\frac14\psi'\left(\frac{x+1}{2}\right)
<
\beta(x)
<
\frac14\psi'\left(\frac{x}{2}\right).
\]

### Inequality (16)

\[
\frac14\psi'\left(\frac{x}{2}+\frac14\right)
<
\beta(x)
<
\frac18\left[
\psi'\left(\frac{x}{2}\right)
+
\psi'\left(\frac{x}{2}+\frac12\right)
\right].
\]

Here, \(\psi'\) denotes the trigamma function.

## Analytical proof

The proof uses the series representations

\[
\beta(x)=
\sum_{n=0}^{\infty}
\left(
\frac{1}{2n+x}
-
\frac{1}{2n+x+1}
\right)
\]

and

\[
\psi'(z)=
\sum_{n=0}^{\infty}\frac{1}{(n+z)^2}.
\]

### Proof of inequality (15)

For each \(n\geq0\), the mean value theorem applied to
\(g(t)=1/(2n+x+t)\) gives a number \(\theta_n\in(0,1)\) such that

\[
\frac{1}{2n+x}-\frac{1}{2n+x+1}
=
\frac{1}{(2n+x+\theta_n)^2}.
\]

Consequently,

\[
\frac{1}{(2n+x+1)^2}
<
\frac{1}{2n+x}-\frac{1}{2n+x+1}
<
\frac{1}{(2n+x)^2}.
\]

Summing over \(n\geq0\) and using the trigamma series yields
inequality (15).

### Proof of inequality (16)

For \(a>0\), consider

\[
f_a(u)=\frac{1}{(a+u)^2},\qquad 0\leq u\leq1.
\]

Since

\[
f_a''(u)=\frac{6}{(a+u)^4}>0,
\]

the function is strictly convex. The midpoint inequality and the
Hermite–Hadamard inequality give

\[
f_a\left(\frac12\right)
<
\int_0^1 f_a(u)\,du
<
\frac{f_a(0)+f_a(1)}{2}.
\]

Evaluating the integral,

\[
\frac{1}{(a+\frac12)^2}
<
\frac1a-\frac1{a+1}
<
\frac12\left(\frac1{a^2}+\frac1{(a+1)^2}\right).
\]

Setting \(a=2n+x\), summing over \(n\geq0\), and applying the
trigamma series gives inequality (16).

### Sharpness comparison

Termwise comparison shows that the lower bound in (16) is strictly
larger than the lower bound in (15), while the upper bound in (16)
is strictly smaller than the upper bound in (15). Thus, inequality
(16) provides a strictly sharper pair of bounds.

## Numerical verification

The script `verify_theorem_2_10.py` uses `mpmath` with 80 decimal
digits of working precision.

- Test points: 1000 logarithmically spaced points.
- Test interval: \([10^{-8},10^8]\).
- Both inequalities (15) and (16) were checked.
- Both strict sharpness comparisons were checked.

**Result: PASS**

All inequalities and sharpness comparisons hold at the tested points.

The numerical tests support the analytical result but do not replace
the proof for all \(x>0\).

## Graphical illustration

The file `theorem_2_10_bounds.png` plots the Nielsen beta function
together with the four bounds.

The graph illustrates the ordering

\[
L_{15}(x)<L_{16}(x)<\beta(x)<U_{16}(x)<U_{15}(x),
\]

where \(L_{15},U_{15}\) denote the bounds in (15), and
\(L_{16},U_{16}\) denote the bounds in (16).

## Files

- `README.md` — project overview and results.
- `proof_theorem_2_10.md` — detailed analytical proof.
- `verify_theorem_2_10.py` — high-precision numerical verification.
- `plot_theorem_2_10.py` — plotting script.
- `theorem_2_10_bounds.png` — graphical comparison of the bounds.

## Conclusion

Theorem 2.10 has been analytically proved and numerically verified.
The second pair of inequalities gives strictly sharper lower and
upper bounds for the Nielsen beta function than the first pair.
