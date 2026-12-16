# Applications to Alternating-Series Remainders

## 1. Source

Mahmoud, M., and Agarwal, R. P. (2016).
*Bounds for Bateman's G-function and its applications*.
Georgian Mathematical Journal, 23(4), 579–586.
https://doi.org/10.1515/gmj-2016-0037

The results below are taken from Section 3, Lemma 3.1,
equations (27)–(31), and their proofs.

The paper uses Bateman's G-function. We use the normalization

\[
G(x)=2\beta(x),\qquad
\beta(x)=\frac12\left[
\psi\left(\frac{x+1}{2}\right)
-\psi\left(\frac{x}{2}\right)
\right].
\]

## 2. General alternating-series remainder

Define

\[
R_n(h)=\left|
\sum_{k=n+1}^{\infty}\frac{(-1)^{k-1}}{k+h}
\right|,
\]

where

\[
h+n+1>0,\qquad
h\ne -1,-2,-3,\ldots.
\]

The paper establishes the identity

\[
R_n(h)=\frac12G(h+n+1)
       =\beta(h+n+1).
\]

Consequently, writing \(a=h+n+1>0\), the main double
inequality for \(G\) gives

\[
\boxed{
\frac{1}{4a^2+3}+\frac{1}{2a}
<
R_n(h)
<
\frac{1}{4a^2}+\frac{1}{2a}.
}
\tag{A}
\]

Equivalently,

\[
\boxed{
\frac{1}{4(h+n+1)^2+3}
+\frac{1}{2(h+n+1)}
<
R_n(h)
<
\frac{1}{4(h+n+1)^2}
+\frac{1}{2(h+n+1)}.
}
\tag{B}
\]

This is a proved application in the original paper.

## 3. Lemma 3.1 and equivalence of the two forms

The paper states the following bounds as Lemma 3.1:

\[
\boxed{
\frac{4(h+n)^2+10(h+n)+9}
{2(h+n+1)\,[4(h+n)^2+8(h+n)+7]}
<
R_n(h)
<
\frac{2(h+n)+3}{4(h+n+1)^2}.
}
\tag{27}
\]

These are algebraically equivalent to (B). To see this, put
\(a=h+n+1\). Then

\[
4(h+n)^2+10(h+n)+9=4a^2+2a+3,
\]

and

\[
4(h+n)^2+8(h+n)+7=4a^2+3.
\]

Thus the lower bound in (27) becomes

\[
\frac{4a^2+2a+3}{2a(4a^2+3)}
=
\frac{1}{4a^2+3}+\frac{1}{2a}.
\]

The upper bound becomes

\[
\frac{2a+1}{4a^2}
=
\frac{1}{4a^2}+\frac{1}{2a}.
\]

Therefore, equation (27) and the bound obtained from equation
(29) are two algebraic forms of the same inequality, not
independent estimates.

## 4. Special case: alternating harmonic-series remainder

Taking \(h=0\), the paper obtains

\[
\boxed{
\frac{4n^2+10n+9}
{2(n+1)(4n^2+8n+7)}
<
\left|
\sum_{k=n+1}^{\infty}\frac{(-1)^{k-1}}{k}
\right|
<
\frac{2n+3}{4(n+1)^2}.
}
\tag{30}
\]

The authors state that this improves the earlier inequality
(25) for \(n>1\).

## 5. Special case: alternating odd-denominator remainder

Taking \(h=-\frac12\), we have

\[
\frac{1}{k+h}=\frac{2}{2k-1},
\]

and hence

\[
R_n\left(-\frac12\right)
=
2\left|
\sum_{k=n+1}^{\infty}
\frac{(-1)^{k-1}}{2k-1}
\right|.
\]

Applying the general bounds to \(R_n(-\frac12)\) and dividing
both sides by \(2\), the paper obtains

\[
\boxed{
\frac{4n^2+6n+5}
{8(2n+1)(n^2+n+1)}
<
\left|
\sum_{k=n+1}^{\infty}
\frac{(-1)^{k-1}}{2k-1}
\right|
<
\frac{n+1}{(2n+1)^2}.
}
\tag{31}
\]

The authors state that this improves the earlier inequality
(26) for \(n>1\).

## 6. Research classification

- Equation (27), Lemma 3.1: proved result in the source.
- Equation (29): the intermediate bound obtained from the
  main inequality for \(G\).
- Equations (30) and (31): proved special cases.
- The improvements over equations (25) and (26) are claims
  made by the authors; their stated range is \(n>1\).
- The conversion \(R_n(h)=\beta(h+n+1)\) is our rewriting
  using \(G=2\beta\).

The higher-order Bernoulli bounds in Section 4, equation (32),
are explicitly presented by the authors as a conjecture.
They are not part of the proved applications recorded here.

## 7. Verification status

The algebraic equivalence of equations (27) and (29) has
been checked symbolically in this note.

Numerical verification was performed using the existing
Nielsen beta implementation with 80-decimal-digit precision:

- General inequality (27)/(29): 61 checks passed.
- Harmonic remainder (30): 201 checks passed.
- Odd-denominator remainder (31): 201 checks passed.
- Total: 463 checks passed.

The output is saved in
`results/alternating_series_bounds_verification.txt`.

These computations provide numerical supporting evidence
for the tested values; they are not analytical proofs and
do not replace the source's theoretical arguments.
