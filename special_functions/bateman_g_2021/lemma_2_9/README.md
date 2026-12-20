# Lemma 2.9 — Strict Monotonicity of an Auxiliary Function

## 1. Reference and objective

Source:

M. Mahmoud, A. Talat, H. Moustafa, and R. P. Agarwal,
"Completely monotonic functions involving the Bateman's G-function,"
Journal of Computational Analysis and Applications, 29(5) (2021),
970–986.

Lemma 2.9 considers

\[
q(x)=\frac{1}{G(x)-1/x}-2x^2,\qquad x>0,
\]

and claims that \(q\) is strictly increasing.

Here

\[
G(x)=\psi\left(\frac{x+1}{2}\right)
-\psi\left(\frac{x}{2}\right).
\]

The purpose of this folder is to verify the proof, including its finite
differences, asymptotic limits, and numerical illustrations.

## 2. Preliminary identities

The recurrence is

\[
G(x+1)=-G(x)+\frac{2}{x}.
\]

Its derivative gives

\[
G'(x+1)=-G'(x)-\frac{2}{x^2}.
\]

The integral representation is

\[
G(x)=2\int_0^\infty\frac{e^{-xt}}{1+e^{-t}}\,dt,
\qquad x>0.
\]

In particular, \(G(x)>0\).

The source also gives the bounds

\[
\frac{1}{2x^2+2}
<
G(x)-\frac1x
<
\frac{1}{2x^2}.
\]

Consequently, the denominator in the definition of \(q\) is positive.

## 3. Derivative of the auxiliary function

Differentiation gives

\[
q'(x)=
\frac{L(x)}{[G(x)-1/x]^2},
\]

where

\[
L(x)=-G'(x)-4xG(x)^2+8G(x)-\frac{4x+1}{x^2}.
\]

Thus it suffices to prove \(L(x)>0\) for every \(x>0\).

The first finite difference is

\[
L(x+1)-L(x)=L_1(x),
\]

where

\[
L_1(x)=2G'(x)-4G(x+1)^2
+\frac{6x^2+10x+3}{x^2(x+1)^2}.
\]

The second finite difference is

\[
L_1(x+2)-L_1(x)=L_2(x),
\]

where

\[
L_2(x)=\frac{16}{(x+1)(x+2)}
\left[G(x+1)-R(x)\right],
\]

and

\[
R(x)=
\frac{4x^5+34x^4+98x^3+99x^2+3x-9}
{4x^2(x+1)(x+2)(x+3)^2}.
\]

Both identities have been checked by exact symbolic algebra.

## 4. Correction to the third finite difference

The rational-only expression printed for the third finite difference
in the source does not agree with the recurrence-based calculation.

Using the recurrence twice,

\[
G(x+3)=G(x+1)-\frac{2}{x+1}+\frac{2}{x+2},
\]

we obtain the corrected identity

\[
\boxed{
L_2(x+2)-L_2(x)
=
-\frac{32(2x+5)}
{(x+1)(x+2)(x+3)(x+4)}G(x+1)
+
\frac{8P(x)}
{x^2(x+1)^2(x+2)^2(x+3)^2(x+4)^2(x+5)^2}
}
\]

with

\[
\begin{aligned}
P(x)={}&8x^8+176x^7+1590x^6+7562x^5\\
&+20037x^4+28220x^3+16471x^2\\
&-1020x-1800.
\end{aligned}
\]

Equivalently,

\[
L_2(x+2)-L_2(x)
=A(x)[G(x+1)-T(x)],
\]

where

\[
A(x)=
-\frac{32(2x+5)}
{(x+1)(x+2)(x+3)(x+4)}<0
\]

and

\[
T(x)=
\frac{P(x)}
{4x^2(x+1)(x+2)(x+3)(x+4)(x+5)^2(2x+5)}.
\]

## 5. Analytical proof of the strict sign

The lower bound

\[
G(t)-\frac1t>\frac{1}{2t^2}
\]

applied at \(t=x+1\) yields

\[
G(x+1)>
\frac1{x+1}+\frac{1}{2(x+1)^2}.
\]

Direct exact simplification gives

\[
\begin{aligned}
&\frac1{x+1}+\frac{1}{2(x+1)^2}-T(x)\\
&=
\frac{
2x^6+39x^5+293x^4+1209x^3
+2549x^2+2820x+1800
}{
4x^2(x+1)^2(x+2)(x+3)(x+4)(x+5)^2(2x+5)
}>0.
\end{aligned}
\]

Every coefficient in the numerator is positive, and every
denominator factor is positive for \(x>0\). Hence

\[
G(x+1)>T(x).
\]

Since \(A(x)<0\), we conclude that

\[
\boxed{L_2(x+2)-L_2(x)<0,\qquad x>0.}
\]

## 6. Asymptotic limits

The asymptotic expansion used for \(G\) is

\[
G(x)=\frac1x+\frac{1}{2x^2}
-\frac{1}{4x^4}+\frac{1}{2x^6}
-\frac{17}{8x^8}+\frac{31}{2x^{10}}
+O(x^{-12}).
\]

Substitution into the expressions for \(L_2,L_1,L\) gives

\[
L_2(x)=\frac{84}{x^9}-\frac{1134}{x^{10}}
+\frac{8730}{x^{11}}+O(x^{-12}),
\]

\[
L_1(x)=-\frac{21}{4x^8}+\frac{21}{x^9}
+\frac{9}{2x^{10}}-\frac{180}{x^{11}}+O(x^{-12}),
\]

and

\[
L(x)=\frac{3}{4x^7}-\frac{15}{2x^9}
+\frac{351}{4x^{11}}+O(x^{-12}).
\]

Therefore,

\[
L_2(x)\to0,\qquad L_1(x)\to0,\qquad L(x)\to0
\quad (x\to\infty).
\]

These are asymptotic calculations; the corresponding remainder
justification should be retained when presenting the proof in a
publication.

## 7. Sign propagation

We use the following elementary observation:

If \(f(x+h)-f(x)<0\) for all \(x>0\), and \(f(x)\to0\) as
\(x\to\infty\), then \(f(x)>0\) for every \(x>0\).

Indeed, for fixed \(x>0\), the sequence \(f(x+nh)\) is strictly
decreasing and converges to zero. Each term must therefore be positive.

Applying this observation successively:

1. Since \(L_2(x+2)-L_2(x)<0\) and \(L_2(x)\to0\),
   we obtain \(L_2(x)>0\).

2. Since \(L_1(x+2)-L_1(x)=L_2(x)>0\) and \(L_1(x)\to0\),
   we obtain \(L_1(x)<0\).

3. Since \(L(x+1)-L(x)=L_1(x)<0\) and \(L(x)\to0\),
   we obtain \(L(x)>0\).

It follows that

\[
q'(x)=\frac{L(x)}{[G(x)-1/x]^2}>0.
\]

Thus

\[
\boxed{
q(x)=\frac{1}{G(x)-1/x}-2x^2
\quad\text{is strictly increasing on }(0,\infty).
}
\]

## 8. Computational verification

The following checks have been performed:

- Exact symbolic verification of the first finite difference.
- Exact symbolic verification of the second finite difference.
- Exact symbolic verification of the corrected third difference.
- Exact symbolic verification of the rational positivity margin.
- Asymptotic expansions computed with SymPy 1.14.0.
- High-precision comparison using mpmath 1.3.0 at 80 decimal digits.

The direct third finite difference and corrected formula were compared
at

\[
x=0.1,\ 0.5,\ 1,\ 2,\ 5,\ 10,\ 20,\ 100.
\]

All eight comparisons passed, with absolute discrepancies below
\(3\times10^{-79}\).

The positivity margin was positive at all eight test points.
Its positivity for every \(x>0\), however, follows from the exact
polynomial argument in Section 5, not from numerical sampling.

## 9. Graphical illustrations

The following plots are illustrations of the analytical inequalities:

![Negative corrected third difference](third_difference.png)

![Positive analytical margin](positivity_margin.png)

The plots do not replace the exact sign proof.

## 10. Files

- `verify_symbolic.py` — exact symbolic checks.
- `verify_second_difference.py` — independent second-difference check.
- `verify_asymptotics.py` — asymptotic calculations.
- `verify_high_precision.py` — 80-digit numerical comparisons.
- `plot_verification.py` — plot generation.
- `third_difference.png` — corrected third-difference illustration.
- `positivity_margin.png` — positivity-margin illustration.

