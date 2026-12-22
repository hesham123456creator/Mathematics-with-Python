# Theorem 2.14 — Analytical Proof

## 1. Original statement

According to K. Nantomah (2019), Theorem 2.14, equation (20), for
every \(x>0\),

\[
\exp\left(\beta(x+1)\right)
\leq
\frac{\Gamma\left(\frac{x}{2}\right)
\Gamma\left(\frac{x}{2}+1\right)}
{\Gamma^2\left(\frac{x}{2}+\frac12\right)}
\leq
\exp\left(\beta(x)\right).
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

Differentiating under the integral sign gives

\[
\beta'(x)=-
\int_0^\infty
\frac{t e^{-xt}}{1+e^{-t}}\,dt<0.
\]

The differentiation is justified by dominated convergence on
compact subintervals of \((0,\infty)\).

Consequently, \(\beta\) is strictly decreasing on \((0,\infty)\).

## 3. Application of the mean value theorem

Define

\[
f(x)=
\ln\Gamma\left(\frac{x}{2}+\frac12\right)
-\ln\Gamma\left(\frac{x}{2}\right).
\]

Using \(\psi(u)=\frac{d}{du}\ln\Gamma(u)\), we obtain

\[
\begin{aligned}
f'(x)
&=\frac12\left[
\psi\left(\frac{x}{2}+\frac12\right)
-\psi\left(\frac{x}{2}\right)
\right]\\
&=\beta(x).
\end{aligned}
\]

Now observe that

\[
\begin{aligned}
f(x+1)-f(x)
={}&\ln\Gamma\left(\frac{x}{2}+1\right)
-\ln\Gamma\left(\frac{x}{2}+\frac12\right)\\
&-\ln\Gamma\left(\frac{x}{2}+\frac12\right)
+\ln\Gamma\left(\frac{x}{2}\right).
\end{aligned}
\]

Thus,

\[
f(x+1)-f(x)
=
\ln\left[
\frac{
\Gamma\left(\frac{x}{2}\right)
\Gamma\left(\frac{x}{2}+1\right)}
{\Gamma^2\left(\frac{x}{2}+\frac12\right)}
\right].
\]

By the mean value theorem, for every \(x>0\), there exists
\(c\in(x,x+1)\) such that

\[
f(x+1)-f(x)=f'(c)=\beta(c).
\]

Therefore,

\[
\boxed{
\ln\left[
\frac{
\Gamma\left(\frac{x}{2}\right)
\Gamma\left(\frac{x}{2}+1\right)}
{\Gamma^2\left(\frac{x}{2}+\frac12\right)}
\right]
=\beta(c),\qquad x<c<x+1.
}
\]

## 4. Use of strict monotonicity

Since \(\beta\) is strictly decreasing and \(x<c<x+1\), we have

\[
\beta(x+1)<\beta(c)<\beta(x).
\]

Combining this with the identity obtained above yields

\[
\boxed{
\beta(x+1)
<
\ln\left[
\frac{
\Gamma\left(\frac{x}{2}\right)
\Gamma\left(\frac{x}{2}+1\right)}
{\Gamma^2\left(\frac{x}{2}+\frac12\right)}
\right]
<
\beta(x).
}
\]

## 5. Final result

Exponentiating the preceding inequalities, and using the
strict monotonicity of the exponential function, we obtain

\[
\boxed{
\exp\left(\beta(x+1)\right)
<
\frac{
\Gamma\left(\frac{x}{2}\right)
\Gamma\left(\frac{x}{2}+1\right)}
{\Gamma^2\left(\frac{x}{2}+\frac12\right)}
<
\exp\left(\beta(x)\right),
\qquad x>0.
}
\]

This proves Theorem 2.14, with strict inequalities.

## 6. Remarks on the proof

1. The original paper states the result with non-strict inequalities.
2. The integral representation establishes that \(\beta'(x)<0\)
   for every \(x>0\).
3. The mean value theorem identifies the logarithm of the Gamma
   ratio with \(\beta(c)\) at an intermediate point
   \(c\in(x,x+1)\).
4. Strict monotonicity then gives both strict inequalities.
5. The finite numerical verification to be performed separately
   will support, but not replace, this analytical proof.

## Reference

K. Nantomah (2019), "New Inequalities for Nielsen's Beta Function,"
Communications in Mathematics and Applications, 10(4), 773–781.

DOI: https://doi.org/10.26713/cma.v10i4.1233.
