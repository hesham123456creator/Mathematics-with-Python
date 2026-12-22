# Theorem 2.12 — Analytical Proof

## 1. Original statement

According to K. Nantomah (2019), Theorem 2.12, equation (17), for
every \(x>0\),

\[
\exp\left(\beta\left(x+\frac12\right)\right)
\leq
\frac{\Gamma\left(\frac{x}{2}\right)
\Gamma\left(\frac{x}{2}+1\right)}
{\Gamma^2\left(\frac{x}{2}+\frac12\right)}
\leq
\exp\left(\frac{1}{2x}\right).
\]

We will prove the stronger strict form.

## 2. Preliminary properties

Recall the definition

\[
\beta(x)=\frac12\left[
\psi\left(\frac{x+1}{2}\right)
-\psi\left(\frac{x}{2}\right)
\right],\qquad x>0.
\]

The Nielsen beta function has the integral representation

\[
\beta(x)=
\int_0^\infty\frac{e^{-xt}}{1+e^{-t}}\,dt.
\]

Differentiating twice under the integral sign gives

\[
\beta''(x)=
\int_0^\infty
\frac{t^2e^{-xt}}{1+e^{-t}}\,dt>0.
\]

The differentiation is justified by dominated convergence on
compact subintervals of \((0,\infty)\).

Therefore, \(\beta\) is strictly convex on \((0,\infty)\).

We also use the recurrence relation

\[
\beta(x+1)=\frac1x-\beta(x).
\]

## 3. Application of the Hermite–Hadamard inequality

For a convex function on \([x,x+1]\), the Hermite–Hadamard
inequality gives

\[
\beta\left(x+\frac12\right)
\leq
\int_x^{x+1}\beta(t)\,dt
\leq
\frac{\beta(x)+\beta(x+1)}2.
\]

Since \(\beta\) is strictly convex, both inequalities are strict:

\[
\beta\left(x+\frac12\right)
<
\int_x^{x+1}\beta(t)\,dt
<
\frac{\beta(x)+\beta(x+1)}2.
\]

Using the recurrence relation,

\[
\frac{\beta(x)+\beta(x+1)}2
=
\frac12\left(\beta(x)+\frac1x-\beta(x)\right)
=
\frac1{2x}.
\]

Consequently,

\[
\boxed{
\beta\left(x+\frac12\right)
<
\int_x^{x+1}\beta(t)\,dt
<
\frac1{2x}.
}
\]

## 4. Evaluation of the integral

From the digamma representation,

\[
\beta(t)=\frac12\left[
\psi\left(\frac t2+\frac12\right)
-\psi\left(\frac t2\right)
\right].
\]

Since \(\psi(u)=\frac{d}{du}\ln\Gamma(u)\), integration yields

\[
\int_x^{x+1}\beta(t)\,dt
=
\left[
\ln\Gamma\left(\frac t2+\frac12\right)
-\ln\Gamma\left(\frac t2\right)
\right]_x^{x+1}.
\]

Therefore,

\[
\int_x^{x+1}\beta(t)\,dt
=
\ln\Gamma\left(\frac{x}{2}+1\right)
-\ln\Gamma\left(\frac{x}{2}+\frac12\right)
-\ln\Gamma\left(\frac{x}{2}+\frac12\right)
+\ln\Gamma\left(\frac{x}{2}\right).
\]

Combining the logarithms gives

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

Thus,

\[
\boxed{
\beta\left(x+\frac12\right)
<
\ln\left[
\frac{
\Gamma\left(\frac{x}{2}\right)
\Gamma\left(\frac{x}{2}+1\right)}
{\Gamma^2\left(\frac{x}{2}+\frac12\right)}
\right]
<
\frac1{2x}.
}
\]

## 5. Final result

Exponentiating the preceding inequalities, and using the
strict monotonicity of the exponential function, we obtain

\[
\boxed{
\exp\left(\beta\left(x+\frac12\right)\right)
<
\frac{
\Gamma\left(\frac{x}{2}\right)
\Gamma\left(\frac{x}{2}+1\right)}
{\Gamma^2\left(\frac{x}{2}+\frac12\right)}
<
\exp\left(\frac1{2x}\right),
\qquad x>0.
}
\]

This proves Theorem 2.12, with strict inequalities.

## 6. Remarks on the proof

1. The original paper states the result with non-strict inequalities.
2. Strict convexity of the Nielsen beta function strengthens both
   inequalities to strict inequalities.
3. The proof follows the original author's Hermite–Hadamard
   approach, with the strictness justified explicitly.
4. The finite numerical verification to be performed separately
   will support, but not replace, this analytical proof.

## Reference

K. Nantomah (2019), "New Inequalities for Nielsen's Beta Function,"
Communications in Mathematics and Applications, 10(4), 773–781.

DOI: https://doi.org/10.26713/cma.v10i4.1233
