# 2017 Lemma 2.1 — Integral Representation and Sign Proof

## 1. Definitions

The Bateman G-function and Nielsen beta function are related by

\[
G(x)=2\beta(x)
=\psi\left(\frac{x+1}{2}\right)
-\psi\left(\frac{x}{2}\right),\qquad x>0.
\]

Define

\[
M(\mu,x)=
\ln\left(1+\frac{1}{x+\mu}\right)
+\frac{2}{x(x+1)}
\]

and

\[
H_\mu(x)=M(\mu,x)-G(x).
\]

## 2. Integral representation

For \(x>0\) and \(\mu>0\), Frullani's integral gives

\[
\ln\left(1+\frac{1}{x+\mu}\right)
=
\int_0^\infty e^{-xt}e^{-\mu t}
\frac{1-e^{-t}}{t}\,dt.
\]

Also,

\[
\frac{2}{x(x+1)}
=
2\int_0^\infty e^{-xt}(1-e^{-t})\,dt,
\]

and

\[
G(x)=2\int_0^\infty
\frac{e^{-xt}}{1+e^{-t}}\,dt.
\]

Combining these representations and simplifying yields

\[
H_\mu(x)=
\int_0^\infty
\frac{e^{-(\mu+1)t}
\left(e^{2t}-1-2te^{\mu t}\right)}
{t(1+e^t)}
e^{-xt}\,dt.
\]

## 3. Sign analysis for mu = 1

Let

\[
m_1(t)=e^{2t}-1-2te^t.
\]

Then

\[
m_1'(t)=2e^t(e^t-1-t)>0,\qquad t>0,
\]

because \(e^t>1+t\) for \(t>0\).

Since \(m_1(0)=0\), it follows that

\[
m_1(t)>0,\qquad t>0.
\]

All remaining factors in the integral kernel are positive. Therefore,

\[
H_1(x)>0,\qquad x>0.
\]

## 4. Sign analysis for mu = 2

Let

\[
m_2(t)=e^{2t}-1-2te^{2t}.
\]

Then

\[
m_2'(t)=-4te^{2t}<0,\qquad t>0.
\]

Since \(m_2(0)=0\), it follows that

\[
m_2(t)<0,\qquad t>0.
\]

Consequently,

\[
H_2(x)<0,\qquad x>0.
\]

## 5. Two-sided inequality

By the definition \(H_\mu(x)=M(\mu,x)-G(x)\),

\[
M(2,x)<G(x)<M(1,x).
\]

Using \(G(x)=2\beta(x)\), we obtain

\[
\boxed{
\frac12\ln\left(1+\frac1{x+2}\right)
+\frac1{x(x+1)}
<
\beta(x)
<
\frac12\ln\left(1+\frac1{x+1}\right)
+\frac1{x(x+1)}
}
\]

for every \(x>0\).

The inequalities are strict.

## 6. Numerical verification

The script

`verification/verify_2017_lemma_2_1_integral.py`

independently compared the direct expression \(M(\mu,x)-G(x)\) with the integral representation.

Test settings:

- Precision: 80 decimal digits.
- Values of \(x\): 0.5, 1, 2, 5, 10, 20.
- Values of \(\mu\): 1 and 2.
- Absolute discrepancy tolerance: \(10^{-60}\).

Results:

- All 12 integral identity comparisons passed.
- All six signs for \(\mu=1\) were positive.
- All six signs for \(\mu=2\) were negative.
- Largest absolute discrepancy was approximately \(1.91\times10^{-81}\).

This numerical verification supports the implementation of the integral identity. It is not, by itself, a proof over the continuous domain.

## 7. Status

The analytical sign argument establishes the two-sided inequality for all \(x>0\).

The numerical verification independently checks the integral implementation at the selected test points.

Source: Mahmoud, Talat and Moustafa (2017), *Some Approximations of the Bateman's G-function*, Journal of Computational Analysis and Applications, 23(6), 1165–1178, Lemma 2.1.
