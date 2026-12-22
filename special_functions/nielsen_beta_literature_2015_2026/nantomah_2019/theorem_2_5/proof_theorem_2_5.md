# Nantomah (2019) — Theorem 2.5

## 1. Statement

For \(x>0\), define

\[
F(x)=e^{1/(x+1)}-\beta(x+1),
\]

where \(\beta\) is Nielsen's beta function.

Theorem 2.5 states that

\[
\boxed{
1+\frac1x-e^{1/(x+1)}
<
\beta(x)
<
e-\ln 2+\frac1x-e^{1/(x+1)}.
}
\tag{13}
\]

## 2. Analytical proof

We use the integral representation

\[
\beta(x)=\int_0^\infty
\frac{e^{-xt}}{1+e^{-t}}\,dt,
\qquad x>0.
\]

Differentiation under the integral sign gives

\[
\beta'(x+1)=-
\int_0^\infty
\frac{t e^{-(x+1)t}}{1+e^{-t}}\,dt.
\]

Differentiating \(F\), we obtain

\[
\begin{aligned}
F'(x)
&=-\frac{e^{1/(x+1)}}{(x+1)^2}
-\beta'(x+1)\\
&=-\int_0^\infty
\left(
e^{1/(x+1)}-\frac1{1+e^{-t}}
\right)t e^{-(x+1)t}\,dt.
\end{aligned}
\]

For every \(x>0\) and \(t>0\),

\[
e^{1/(x+1)}>1>
\frac1{1+e^{-t}}.
\]

The remaining factors in the integrand are positive. Hence

\[
F'(x)<0.
\]

Thus \(F\) is strictly decreasing on \((0,\infty)\).

## 3. Endpoint limits

Since

\[
\lim_{x\to\infty}e^{1/(x+1)}=1,
\qquad
\lim_{x\to\infty}\beta(x+1)=0,
\]

we have

\[
\lim_{x\to\infty}F(x)=1.
\]

Also, using \(\beta(1)=\ln 2\),

\[
\lim_{x\to0^+}F(x)=e-\ln 2.
\]

Strict monotonicity therefore yields

\[
1<F(x)<e-\ln 2,
\qquad x>0.
\]

## 4. Derivation of the bounds

The recurrence relation for Nielsen's beta function is

\[
\beta(x+1)=\frac1x-\beta(x).
\]

Consequently,

\[
\begin{aligned}
F(x)
&=e^{1/(x+1)}-\beta(x+1)\\
&=e^{1/(x+1)}-\frac1x+\beta(x),
\end{aligned}
\]

so

\[
\beta(x)=F(x)+\frac1x-e^{1/(x+1)}.
\]

Substituting

\[
1<F(x)<e-\ln2
\]

gives

\[
\boxed{
1+\frac1x-e^{1/(x+1)}
<
\beta(x)
<
e-\ln2+\frac1x-e^{1/(x+1)}.
}
\]

This completes the analytical proof. Both inequalities are strict.

## 5. Verification status

- Analytical proof: complete.
- High-precision numerical verification: pending.
- Graphical verification: pending.
