# Lemma 3.1 — Bounds for the Error of an Alternating Series

## 1. Source and objective

**Source:** Mansour Mahmoud and Hanan Almuashi (2017),
"On some inequalities of the Bateman's G-function",
Journal of Computational Analysis and Applications, Vol. 22, No. 4,
pp. 672–683.

This record studies Section 3.1, Lemma 3.1, equation (29).

The purpose is to reconstruct the lemma from equations (15) and (28),
check its normalization, establish the asymptotic sharpness of the
resulting bounds, and record numerical verification separately.

## 2. Definitions and source statements

The Bateman G-function is

\[
G(x)=\psi\left(\frac{x+1}{2}\right)
     -\psi\left(\frac{x}{2}\right), \qquad x>0.
\]

Theorem 2, equation (15), states that for every positive integer \(m\),

\[
\sum_{r=1}^{2m}
 \frac{(2^{2r}-1)B_{2r}}{r x^{2r}}
<
G(x)-\frac1x
<
\sum_{r=1}^{2m-1}
 \frac{(2^{2r}-1)B_{2r}}{r x^{2r}}.
\tag{15}
\]

For \(n\in\mathbb N\), \(l>-n-1\), and \(-l\notin\mathbb N\),
equation (28) gives

\[
\left|
\sum_{r=n+1}^{\infty}\frac{(-1)^{r-1}}{r+l}
\right|
=\frac12G(l+n+1).
\tag{28}
\]

Set

\[
x=l+n+1>0,
\qquad
A_{n,l}=
\left|\sum_{r=n+1}^{\infty}
\frac{(-1)^{r-1}}{r+l}\right|.
\]

Then

\[
A_{n,l}=\frac12G(x).
\]

## 3. Normalization check and discrepancy in the printed lemma

Substituting equation (28) into Theorem 2 requires dividing the
inequality in equation (15) by \(2\).

Since

\[
\frac12G(x)=\frac1{2x}
+\frac12\left(G(x)-\frac1x\right),
\]

the resulting bounds are

\[
\boxed{
\begin{aligned}
\frac1{2x}
+\sum_{r=1}^{2m}
\frac{(2^{2r}-1)B_{2r}}{2r x^{2r}}
&< A_{n,l}\\
&<
\frac1{2x}
+\sum_{r=1}^{2m-1}
\frac{(2^{2r}-1)B_{2r}}{2r x^{2r}},
\end{aligned}
}
\tag{29-corrected}
\]

where \(x=l+n+1\).

The rendered page containing Lemma 3.1, equation (29), appears to
print \(2/x\) as its leading term and twice the coefficients appearing
in the corrected expression above. This is inconsistent with
equations (15) and (28): the printed normalization is four times the
normalization obtained by direct substitution.

This discrepancy is recorded rather than silently correcting the
source. The corrected inequality is the one derived from the two
preceding source equations.

## 4. Analytical proof

Let

\[
c_r=\frac{(2^{2r}-1)B_{2r}}{r}.
\]

By Theorem 2,

\[
\sum_{r=1}^{2m}\frac{c_r}{x^{2r}}
<
G(x)-\frac1x
<
\sum_{r=1}^{2m-1}\frac{c_r}{x^{2r}}.
\]

Adding \(1/x\) and dividing by \(2\) gives

\[
\frac1{2x}+\sum_{r=1}^{2m}\frac{c_r}{2x^{2r}}
<
\frac12G(x)
<
\frac1{2x}+\sum_{r=1}^{2m-1}\frac{c_r}{2x^{2r}}.
\]

Using \(A_{n,l}=G(x)/2\) and \(x=l+n+1\) proves
(29-corrected), for all source-admissible parameters.

The series in equation (28) is convergent: because \(l>-n-1\),
the denominators \(r+l\) are positive for \(r\ge n+1\), decrease
reciprocally to zero, and the alternating-series test applies.

## 5. Asymptotic sharpness

The asymptotic expansion associated with Theorem 2 gives, for each
fixed positive integer \(k\),

\[
\lim_{x\to\infty}
x^{2k}\left[
G(x)-\frac1x-\sum_{r=1}^{k-1}\frac{c_r}{x^{2r}}
\right]=c_k.
\]

Consequently,

\[
\boxed{
\lim_{x\to\infty}
x^{2k}\left[
A_{n,l}-\frac1{2x}
-\sum_{r=1}^{k-1}\frac{c_r}{2x^{2r}}
\right]=\frac{c_k}{2},
}
\tag{30}
\]

where \(n\) is fixed and \(l\to\infty\), so that \(x=l+n+1\to\infty\).

In particular,

\[
\lim_{x\to\infty}xA_{n,l}=\frac12.
\]

The successive limits in (30) determine the coefficients of the
asymptotic expansion uniquely. Thus the leading coefficient and each
successive Bernoulli coefficient in the corrected expansion are
asymptotically forced. This is the asymptotic-coefficient sharpness
of the corrected bounds.

## 6. Parameter conditions

The source assumes

\[
n\in\mathbb N,\qquad l>-n-1,\qquad -l\notin\mathbb N.
\]

The condition \(l>-n-1\) implies \(x>0\) and ensures that every
denominator in the alternating tail is positive.

The additional restriction \(-l\notin\mathbb N\) is retained because
it is part of the source's stated domain. The derivation through
\(x>0\) does not, by itself, require this additional restriction.

## 7. Numerical verification

The reproducible script

`verify_lemma_3_1.py`

was executed successfully using 80 decimal digits of working
precision.

The verification covered six admissible parameter pairs:

\[
(n,l)=(1,0),\ (1,0.5),\ (2,0.25),\
(3,1.2),\ (4,-0.5),\ (1,3).
\]

For each pair, four truncation orders \(m=1,2,3,4\) were tested.

Results:

- Direct alternating-series checks: 6/6 passed.
- Corrected inequality checks: 24/24 passed.
- Overall numerical verification: PASS.

For the direct-series checks, the finite partial sum was evaluated
through \(N=100000\). Its error was compared with the alternating
series remainder bound

\[
\left|A_{n,l}-\left|
\sum_{r=n+1}^{N}\frac{(-1)^{r-1}}{r+l}
\right|\right|
\leq \frac{1}{N+1+l}.
\]

The exact tail used for the high-precision inequality comparisons
was evaluated through

\[
A_{n,l}=\frac12\left[
\psi\left(\frac{x+1}{2}\right)
-\psi\left(\frac{x}{2}\right)\right].
\]

The results were saved in `numerical_results.csv`.

These computations provide reproducible numerical evidence. They
are not a substitute for the analytical proof in Section 4.

### First Bernoulli correction

Since

\[
c_1=(2^2-1)B_2=\frac12,
\]

the first correction in the expansion of \(G(x)/2\) is

\[
\frac{c_1}{2x^2}=\frac{1}{4x^2}.
\]

Thus

\[
\boxed{
\lim_{x\to\infty}
x^2\left(\frac{G(x)}2-\frac1{2x}\right)=\frac14.
}
\]

The numerical diagnostic gave:

\[
\begin{array}{c|c}
x & x^2\left(G(x)/2-1/(2x)\right)\\ \hline
100 & 0.2499875024989382741\ldots\\
500 & 0.2499995000039999320\ldots\\
1000 & 0.2499998750002499990\ldots
\end{array}
\]

These values approach the theoretical limit \(1/4\).

## 8. Graphical verification

Two figures were generated by `plot_lemma_3_1.py` and visually
inspected.

1. `plots/lemma_3_1_corrected_bounds.png`

   Displays the exact value \(G(x)/2\) together with the corrected
   lower and upper bounds for \(m=1\) and \(m=2\). The figure shows
   the bounds approaching the exact curve as \(x\) increases.

   The \(m=2\) lower-bound curve becomes negative near the left
   endpoint of the plotted interval. This does not contradict the
   inequality: a lower bound need only remain below the exact
   positive value. It is simply less informative in that region.

2. `plots/lemma_3_1_first_bernoulli_correction.png`

   Displays

   \[
   x^2\left(\frac{G(x)}2-\frac1{2x}\right)
   \]

   and the horizontal reference line \(1/4\). The plotted curve
   approaches the theoretical first Bernoulli coefficient from
   below.

Both figures are PNG files with dimensions \(3000\times1800\)
pixels. Their formulas, normalization, legends, and main graphical
features were inspected.

The figures illustrate the analytical results; they do not replace
the proof.

## 9. Research conclusion

The corrected inequality (29-corrected) follows directly from
Theorem 2, equation (15), and the identity (28).

The normalization visible in the printed Lemma 3.1 appears
inconsistent with those two preceding source equations by a factor
of four. The discrepancy has been retained explicitly rather than
silently changing the source statement.

The analytical derivation and asymptotic-coefficient sharpness
argument are established. The high-precision numerical checks
passed for all tested parameter pairs and truncation orders, and
the two generated figures have been inspected.

The mathematical proof remains the basis of the result; numerical
verification and plots provide supporting computational evidence.
