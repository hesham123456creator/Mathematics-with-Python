# Analytical Proof of Theorem 2.18 (Nantomah, 2019)

## 1. Original theorem

For every \(x>0\), Nantomah [2019, Theorem 2.18, inequality (23)] states that

\[
\frac{1}{\sqrt{\pi}}\exp\{x\beta(x+1)\}
\leq
\frac{\Gamma\left(\frac{x}{2}+1\right)}
{\Gamma\left(\frac{x}{2}+\frac12\right)}
\leq
\frac{2^x}{\sqrt{\pi}}.
\]

Here \(\beta\) denotes Nielsen's beta function,

\[
\beta(t)=\frac12\left[
\psi\left(\frac{t+1}{2}\right)
-\psi\left(\frac{t}{2}\right)
\right],\qquad t>0.
\]

We prove the stronger strict inequalities.

## 2. Preliminary properties

The integral representation of Nielsen's beta function is

\[
\beta(t)=\int_0^\infty
\frac{e^{-tu}}{1+e^{-u}}\,du,\qquad t>0.
\]

Differentiating under the integral sign gives

\[
\beta'(t)=-
\int_0^\infty
\frac{u e^{-tu}}{1+e^{-u}}\,du<0.
\]

Thus, \(\beta\) is strictly decreasing on \((0,\infty)\).

Moreover,

\[
\beta(1)=\int_0^\infty\frac{e^{-u}}{1+e^{-u}}\,du
=\int_0^1\frac{dv}{1+v}
=\ln 2,
\]

where \(v=e^{-u}\).

## 3. Proof of the strict inequalities

Define

\[
F(x)=
\ln\Gamma\left(\frac{x}{2}+1\right)
-\ln\Gamma\left(\frac{x}{2}+\frac12\right),
\qquad x\geq 0.
\]

Using \(\psi(z)=\frac{d}{dz}\ln\Gamma(z)\), we obtain

\[
\begin{aligned}
F'(x)
&=\frac12\left[
\psi\left(\frac{x}{2}+1\right)
-\psi\left(\frac{x}{2}+\frac12\right)
\right]\\
&=\beta(x+1).
\end{aligned}
\]

Also, since \(\Gamma(1)=1\) and \(\Gamma(1/2)=\sqrt{\pi}\),

\[
F(0)=-\frac12\ln\pi.
\]

Apply the mean value theorem to \(F\) on \([0,x]\). There exists
\(c\in(0,x)\) such that

\[
F(x)-F(0)=xF'(c)=x\beta(c+1).
\]

Since \(0<c<x\), we have \(1<c+1<x+1\). The strict decrease of
\(\beta\) therefore yields

\[
\beta(x+1)<\beta(c+1)<\beta(1)=\ln2.
\]

Multiplying by \(x>0\), and using the mean value theorem identity,

\[
x\beta(x+1)
<
F(x)+\frac12\ln\pi
<
x\ln2.
\]

Equivalently,

\[
-\frac12\ln\pi+x\beta(x+1)
<
F(x)
<
-\frac12\ln\pi+x\ln2.
\]

Exponentiating gives

\[
\boxed{
\frac{1}{\sqrt{\pi}}e^{x\beta(x+1)}
<
\frac{\Gamma\left(\frac{x}{2}+1\right)}
{\Gamma\left(\frac{x}{2}+\frac12\right)}
<
\frac{2^x}{\sqrt{\pi}},
\qquad x>0.
}
\]

This proves the strict form of Theorem 2.18.

## 4. Conclusion

The two non-strict inequalities stated by Nantomah are valid, and the
argument above establishes the stronger strict form for every \(x>0\).

The proof relies on:
1. The integral representation and strict decrease of Nielsen's beta function.
2. The identity \(\beta(1)=\ln 2\).
3. The derivative identity \(F'(x)=\beta(x+1)\).
4. The classical mean value theorem.

The analytical proof is independent of numerical testing. Numerical
verification will be carried out separately.

## Reference

K. Nantomah, "New Inequalities for Nielsen's Beta Function,"
*Communications in Mathematics and Applications*, 10(4) (2019),
773--781, Theorem 2.18, inequality (23), p. 779.
DOI: https://doi.org/10.26713/cma.v10i4.1233
