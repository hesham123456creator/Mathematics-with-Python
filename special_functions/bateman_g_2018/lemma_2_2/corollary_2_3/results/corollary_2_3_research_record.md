# Corollary 2.3 — Source Discrepancy and Corrected Identity

## 1. Source information

Paper: "Generalized Bateman's G-function and its bounds"

Authors: Mansour Mahmoud and Hanan Almuashi

Journal: Journal of Computational Analysis and Applications,
Volume 24, Number 1, 2018, pages 23–40.

## 2. Definitions

The generalized Bateman function is defined by

\[
G_h(x)=\psi\left(\frac{x+h}{2}\right)
       -\psi\left(\frac{x}{2}\right),
\qquad 0<h<2,\quad x>0.
\]

The ordinary Bateman function is \(G(x)=G_1(x)\).

## 3. Lemma 2.2 as printed in the paper

For \(0<h<2\), \(x>0\), and \(m\in\mathbb N\), the paper states

\[
G_h(mx)=\frac1m\sum_{r=0}^{m-1}
G_{h/m}\left(x+\frac{2r}{m}\right).
\]

This identity was established analytically using the integral
representation of \(G_h\) and a finite geometric sum.

## 4. Corollary 2.3 as printed in the paper

The paper prints

\[
G(mx)=\frac1m\sum_{r=0}^{m-1}
G_1\left(x+\frac{2r}{m}\right).
\]

This formula does not follow from Lemma 2.2 by setting \(h=1\).

## 5. Correct consequence of Lemma 2.2

Since \(G(x)=G_1(x)\), setting \(h=1\) in Lemma 2.2 gives

\[
\boxed{
G(mx)=\frac1m\sum_{r=0}^{m-1}
G_{1/m}\left(x+\frac{2r}{m}\right).
}
\]

Thus, the parameter on the right-hand side must be \(1/m\), not \(1\).

The corrected identity is an immediate consequence of Lemma 2.2.

## 6. Numerical verification

Using mpmath with 50 decimal digits of precision, we tested

\[
G_h(mx)=\frac1m\sum_{r=0}^{m-1}
G_{h/m}\left(x+\frac{2r}{m}\right)
\]

for the following parameter choices:

| h | x | m | Absolute error |
|---:|---:|---:|---:|
| 0.5 | 0.7 | 2 | 0 |
| 1.0 | 1.3 | 3 | 6.6819118e-52 |
| 1.5 | 2.0 | 4 | 0 |
| 1.9 | 0.25 | 5 | 0 |

All four tests passed.

The printed formula was also tested for \(x=0.7\), \(m=2\).
Its two sides were unequal:

\[
G(1.4)\ne \frac12\bigl(G(0.7)+G(1.7)\bigr).
\]

In particular, the right-hand side equals \(1/0.7\), by the
ordinary Bateman recurrence.

## 7. Mathematical conclusion

The corrected formula is rigorously justified by Lemma 2.2.
The numerical tests provide independent computational checks.

The formula printed as Corollary 2.3 appears to contain a
parameter misprint: \(G_1\) should be \(G_{1/m}\).

This source discrepancy is recorded explicitly. The printed
statement is not silently replaced by the corrected identity.

## 8. Verification status

- Lemma 2.2: analytically verified.
- Correct consequence for Corollary 2.3: analytically established.
- Numerical tests: 4/4 passed.
- Printed Corollary 2.3: inconsistent with Lemma 2.2 and the
  numerical test; apparent source misprint documented.
- Numerical evidence is not used as a substitute for proof.
