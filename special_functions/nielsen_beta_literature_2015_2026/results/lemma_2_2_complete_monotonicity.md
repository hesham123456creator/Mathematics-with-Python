# Complete Monotonicity — Lemma 2.2

## 1. Source and normalization

Source: Mahmoud and Agarwal (2016), *Bounds for Bateman's G-function and its applications*, Lemma 2.2.

We use the normalization

\[
G(x)=2\beta(x),
\qquad
\beta(x)=\frac12\left[
\psi\left(\frac{x+1}{2}\right)
-\psi\left(\frac{x}{2}\right)
\right].
\]

The integral representation is

\[
\beta(x)=\int_0^\infty
\frac{e^{-xt}}{1+e^{-t}}\,dt,
\qquad x>0.
\]

## 2. First assertion

For \(a\leq 1\), define

\[
f_a(x)=\beta(x)-\frac{a}{2x}.
\]

Since

\[
\frac1x=\int_0^\infty e^{-xt}\,dt,
\]

we obtain

\[
f_a(x)=\int_0^\infty e^{-xt}K_a(t)\,dt,
\]

where

\[
K_a(t)=\frac1{1+e^{-t}}-\frac a2.
\]

The identity

\[
K_a(t)=\frac{1-a}{2}
+\frac12\tanh\left(\frac t2\right)
\]

shows that \(K_a(t)>0\) for \(t>0\) and \(a\leq1\).

Differentiating under the integral sign gives

\[
(-1)^n f_a^{(n)}(x)
=\int_0^\infty t^n e^{-xt}K_a(t)\,dt>0
\]

for every integer \(n\geq0\) and \(x>0\).

Thus \(f_a\) is strictly completely monotonic.

## 3. Second assertion

For \(a<0\) and \(r\geq2\), define

\[
f_{a,r}(x)=\beta(x)-\frac{a}{2x^r}.
\]

Using

\[
\frac1{x^r}
=\frac1{\Gamma(r)}
\int_0^\infty t^{r-1}e^{-xt}\,dt,
\]

we obtain

\[
f_{a,r}(x)=\int_0^\infty e^{-xt}K_{a,r}(t)\,dt,
\]

where

\[
K_{a,r}(t)=
\frac1{1+e^{-t}}
-\frac{a\,t^{r-1}}{2\Gamma(r)}.
\]

For \(t>0\), the first term is positive. Since \(a<0\) and
\(\Gamma(r)>0\), the second term is also positive. Hence

\[
K_{a,r}(t)>0.
\]

Consequently,

\[
(-1)^n f_{a,r}^{(n)}(x)
=\int_0^\infty t^n e^{-xt}K_{a,r}(t)\,dt>0
\]

for every integer \(n\geq0\) and \(x>0\).

Thus \(f_{a,r}\) is strictly completely monotonic.

## 4. Differentiation under the integral sign

Fix \(x_0>0\) and consider \(x\) in the compact neighborhood
\([x_0/2,3x_0/2]\). Then

\[
e^{-xt}\leq e^{-x_0t/2},\qquad t>0.
\]

For the second assertion, the absolute value of the \(n\)-th
differentiated integrand is therefore bounded by

\[
C\,t^n(1+t^{r-1})e^{-x_0t/2},
\]

for a suitable constant \(C>0\). This function is integrable
on \((0,\infty)\). The first assertion is covered by the same
argument, with the polynomial factor \(1+t^{r-1}\) replaced
by a constant. Differentiation under the integral sign is
therefore justified by dominated convergence, for every
integer \(n\geq0\).

## 5. Numerical verification

The following project scripts provide supplementary numerical checks:

- `verification/verify_complete_monotonicity.py`
- `verification/test_integral_representation.py`

The expanded complete-monotonicity script evaluated the signed
derivatives

\[
(-1)^n f^{(n)}(x)
\]

at the six positive points

\[
x\in\{0.1,\ 0.5,\ 1,\ 2,\ 5,\ 10\},
\]

for derivative orders \(n=0,\ldots,6\).

**First assertion:** The tested parameter values were
\(a=1,\ 0.5,\ -1\). All

\[
3\times6\times7=126
\]

signed-derivative evaluations passed.

**Second assertion:** The tested parameter values were
\(r=2,3,4\) and \(a=-0.5,-1,-2\). All

\[
3\times3\times6\times7=378
\]

signed-derivative evaluations passed.

Thus, all 504 numerical checks passed for the tested parameter
values, points, and derivative orders.

These finite numerical tests are supporting evidence only.
They do not establish complete monotonicity for all admissible
parameters and all \(x>0\). The proof is the positive-kernel
integral representation and the differentiation justification
given in Sections 2–4.

## 6. Research status

The two complete-monotonicity assertions are published results
attributed to Lemma 2.2 of the cited source.

The Laplace-kernel arguments above are our explicit derivation
in the Nielsen-beta normalization \(G=2\beta\).

Bibliographic details beyond the author names, year, and title
must be checked against the original publication before the
final literature database entry is completed.

## 7. Graphical illustrations

Two figures have been generated to illustrate the behavior of the functions
and their signed derivatives.

### 7.1 Function profiles

File: `plots/lemma_2_2_function_profiles.png`

The left panel plots

\[
f_a(x)=\beta(x)-\frac{a}{2x}
\]

for \(a=1,\ 0.5,\ -1\), over \(0.1\leq x\leq10\).

The right panel plots

\[
f_{a,r}(x)=\beta(x)-\frac{a}{2x^r}
\]

for \(a=-1\) and \(r=2,\ 3,\ 4\), over the same interval.

These profiles illustrate positivity and the variation of the functions
for representative admissible parameter values. The different magnitudes
of the curves, particularly near the left endpoint in the second panel,
should be taken into account when comparing their visual scales.

### 7.2 Signed derivatives

File: `plots/lemma_2_2_signed_derivatives.png`

The left panel plots

\[
(-1)^n f_1^{(n)}(x),
\qquad
f_1(x)=\beta(x)-\frac{1}{2x},
\]

and the right panel plots

\[
(-1)^n f_{-1,2}^{(n)}(x),
\qquad
f_{-1,2}(x)=\beta(x)+\frac{1}{2x^2},
\]

for derivative orders \(n=0,\ldots,4\) and \(0.2\leq x\leq5\).

The plotted signed derivatives are positive throughout the displayed
range, illustrating the alternating derivative-sign property in two
representative cases.

### 7.3 Interpretation and limitations

The figures provide visual support for the analytical conclusions.
They illustrate selected parameter values, a finite interval, and
derivative orders only up to four. They do not establish the assertions
for every admissible parameter, every \(x>0\), or every integer
\(n\geq0\).

The rigorous conclusions remain those established by the positive
Laplace-kernel representations and the differentiation-under-the-
integral justification in Sections 2–4.

The figures were generated using:

- `verification/plot_lemma_2_2.py`
- `plots/lemma_2_2_function_profiles.png`
- `plots/lemma_2_2_signed_derivatives.png`
