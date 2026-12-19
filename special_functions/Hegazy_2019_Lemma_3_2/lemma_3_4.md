# Hegazy et al. (2019), Lemma 3.4

## 1. Statement

Let
\[
G(x)=\psi\left(\frac{x+1}{2}\right)-\psi\left(\frac{x}{2}\right),
\qquad s=\sqrt{\frac23}.
\]

Lemma 3.4 states that
\[
\begin{aligned}
&\ln\left(1+\frac1{x+s}\right)
+\frac{1+s}{x(x+1)}
+\frac1{6\sqrt6\,x^4}
\\
&\qquad <G(x)\\
&\qquad <
\ln\left(1+\frac1{x-s}\right)
+\frac{1-s}{x(x+1)}
-\frac1{6\sqrt6\,x^4}.
\end{aligned}
\]

The lower bound holds for \(x\geq2\), and the upper bound
holds for \(x>\sqrt{2/3}\).

## 2. Auxiliary functions

Following the original paper, define
\[
T(x)=
\ln\left(1+\frac1{x-s}\right)
+\frac{1-s}{x(x+1)}
-\frac1{6\sqrt6\,x^4}-G(x),
\quad x>s,
\]
and
\[
Q(x)=G(x)
-\ln\left(1+\frac1{x+s}\right)
-\frac{1+s}{x(x+1)}
-\frac1{6\sqrt6\,x^4}.
\]

The upper inequality is equivalent to \(T(x)>0\), and the
lower inequality is equivalent to \(Q(x)>0\).

## 3. Proof strategy in the original paper

The paper uses the functional equation of the digamma function
to derive recurrence identities for the derivatives:
\[
T'(x+2)-T'(x)
=
\frac{2l(x)}
{81x^5(1+x)^2(2+x)^5(3+x)^2
\displaystyle\sum_{i=0}^3(x+i-s)},
\]
and
\[
Q'(x+2)-Q'(x)
=
\frac{2u(x-2)}
{81x^5(1+x)^2(2+x)^5(3+x)^2
\displaystyle\sum_{i=0}^3(x+i+s)}.
\]

Here \(l\) and \(u\) are the degree-12 polynomials printed
in the proof of Lemma 3.4 (original printed pages 126–127).

The exact coefficient checks recorded in
`verify_lemma_3_4_coefficients.py` establish that every
coefficient of both polynomials is positive. Consequently,
\[
l(x)>0\quad(x>0),\qquad u(x)>0\quad(x\geq0).
\]

The denominators in the displayed recurrence identities are
positive on the relevant domains. Thus the recurrence differences
are positive on the domains used in the paper.

The paper also uses
\[
T'(x)\longrightarrow0,\qquad Q'(x)\longrightarrow0,
\]
and
\[
T(x)\longrightarrow0,\qquad Q(x)\longrightarrow0
\quad (x\to\infty).
\]

The recurrence monotonicity argument then gives \(T'(x)<0\)
and \(Q'(x)<0\) on their respective domains. Since both functions
tend to zero at infinity, this yields \(T(x)>0\) and \(Q(x)>0\),
which are the two inequalities of Lemma 3.4.

**Verification note:** The polynomial coefficient signs have been
checked exactly. The recurrence identities are transcribed from
the original paper; a separate independent symbolic derivation of
those identities has not yet been recorded. The numerical checks
below are supporting evidence and are not a substitute for that
symbolic derivation.

## 4. Numerical verification

The script `verify_lemma_3_4.py` evaluates the two inequality gaps
using the digamma representation of \(G(x)\), with 60 decimal
digits of working precision.

It samples 600 logarithmically spaced points in each of the
following truncated domains:
- Lower inequality: \([2,100]\).
- Upper inequality: \((\sqrt{2/3}+10^{-4},100]\).

The reported minimum sampled gaps are:

| Inequality | Minimum sampled gap |
|---|---:|
| Lower bound | \(4.5608008488414368760\times10^{-9}\) |
| Upper bound | \(4.7515399124210167428\times10^{-9}\) |

Both numerical tests passed.

The graph is saved as `lemma_3_4_verification.png`.

These finite-grid tests support the inequalities but do not prove
them over the full continuous domains.

## 5. Conclusion

The exact coefficient-sign checks and the recurrence-based proof
strategy in Hegazy et al. (2019) support Lemma 3.4. The numerical
verification also passed on both sampled domains.

The recurrence identities should be independently re-derived
symbolically before this work is described as a fully independent
reproduction of the original proof.
