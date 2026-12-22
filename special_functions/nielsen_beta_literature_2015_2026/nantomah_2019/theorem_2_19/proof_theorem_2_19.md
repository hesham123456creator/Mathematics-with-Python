# Theorem 2.19 — Nantomah (2019)

## 1. Original inequality

For every \(x>0\), Nantomah's Theorem 2.19 states

\[
\frac{1}{\sqrt{\pi}}
\exp\left\{\frac{x}{2}\beta\left(1+\frac{x}{2}\right)\right\}
\leq
\frac{\Gamma(1+x/2)}{\Gamma(1/2+x/2)}
\leq
\frac{1}{\sqrt{\pi}}
\exp\left\{\frac{x}{2}\left(\ln 2+\beta(x+1)\right)\right\}.
\]

Here \(\beta\) denotes Nielsen's beta function.

## 2. Integral representation and convexity

For \(t>0\), Nielsen's beta function has the integral representation

\[
\beta(t)=\int_0^\infty
\frac{e^{-tu}}{1+e^{-u}}\,du.
\]

Differentiating under the integral sign gives

\[
\beta'(t)=-
\int_0^\infty
\frac{u e^{-tu}}{1+e^{-u}}\,du<0
\]

and

\[
\beta''(t)=
\int_0^\infty
\frac{u^2 e^{-tu}}{1+e^{-u}}\,du>0.
\]

Consequently, \(\beta\) is strictly decreasing and strictly convex on
\((0,\infty)\).

We also use the identity

\[
\beta(t)=\frac12\left[
\psi\left(\frac{t+1}{2}\right)
-\psi\left(\frac{t}{2}\right)
\right],
\]

where \(\psi\) is the digamma function.

## 3. Gamma-ratio identity

Define

\[
F(x)=
\ln\Gamma\left(1+\frac{x}{2}\right)
-\ln\Gamma\left(\frac12+\frac{x}{2}\right).
\]

Using the digamma identity above, differentiation yields

\[
\begin{aligned}
F'(x)
&=\frac12\left[
\psi\left(1+\frac{x}{2}\right)
-\psi\left(\frac12+\frac{x}{2}\right)
\right]\\
&=\beta(x+1).
\end{aligned}
\]

Moreover,

\[
F(0)=\ln\Gamma(1)-\ln\Gamma(1/2)
=-\frac12\ln\pi.
\]

Therefore,

\[
F(x)+\frac12\ln\pi
=\int_0^x\beta(t+1)\,dt
=\int_1^{x+1}\beta(s)\,ds.
\]

## 4. Application of the Hermite–Hadamard inequality

Since \(\beta\) is strictly convex, the strict Hermite–Hadamard
inequality on the interval \([1,x+1]\), for \(x>0\), gives

\[
\beta\left(1+\frac{x}{2}\right)
<
\frac1x\int_1^{x+1}\beta(t)\,dt
<
\frac{\beta(1)+\beta(x+1)}{2}.
\]

The integral representation gives

\[
\beta(1)=\int_0^\infty\frac{e^{-u}}{1+e^{-u}}\,du
=\ln 2.
\]

Thus,

\[
\beta\left(1+\frac{x}{2}\right)
<
\frac{F(x)+\frac12\ln\pi}{x}
<
\frac{\ln2+\beta(x+1)}{2}.
\]

Multiplying by \(x>0\), we obtain

\[
\frac{x}{2}\beta\left(1+\frac{x}{2}\right)
<
F(x)+\frac12\ln\pi
<
\frac{x}{2}\left(\ln2+\beta(x+1)\right).
\]

Exponentiating and using the definition of \(F(x)\) proves

\[
\boxed{
\frac{1}{\sqrt{\pi}}
\exp\left\{\frac{x}{2}\beta\left(1+\frac{x}{2}\right)\right\}
<
\frac{\Gamma(1+x/2)}{\Gamma(1/2+x/2)}
<
\frac{1}{\sqrt{\pi}}
\exp\left\{\frac{x}{2}\left(\ln2+\beta(x+1)\right)\right\}
}
\]

for every \(x>0\).

## 5. Conclusion

Both inequalities are strict because Nielsen's beta function is
strictly convex on \((0,\infty)\). Hence the displayed result is a
strict strengthening of the non-strict inequalities in Theorem 2.19.

## Reference

K. Nantomah, “New Inequalities for Nielsen's Beta Function,”
*Communications in Mathematics and Applications*, 10(4) (2019),
773–781. DOI: https://doi.org/10.26713/cma.v10i4.1233.
