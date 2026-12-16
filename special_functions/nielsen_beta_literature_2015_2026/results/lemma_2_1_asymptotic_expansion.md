# Lemma 2.1: Asymptotic Expansion of Nielsen's Beta Function

## 1. Source

Mahmoud, M., and Agarwal, R. P. (2016).
"Bounds for Bateman's G-function and its applications."
*Georgian Mathematical Journal*, 23(4), 579–586.
DOI: 10.1515/gmj-2016-0037.

The result is stated as Lemma 2.1 in the paper.

## 2. Original asymptotic expansion

The paper defines Bateman's G-function by

\[
G(x)=\psi\left(\frac{x+1}{2}\right)
-\psi\left(\frac{x}{2}\right),
\]

where \(\psi\) is the digamma function.

Lemma 2.1 establishes

\[
\boxed{
G(x)\sim \frac{1}{x}
+\sum_{k=1}^{\infty}
\frac{(2^{2k}-1)B_{2k}}{k x^{2k}},
\qquad x\to\infty.
}
\]

Here \(B_{2k}\) denotes the Bernoulli numbers.

## 3. Conversion to Nielsen's beta function

We use the normalization

\[
\beta(x)=\frac{1}{2}G(x).
\]

Consequently,

\[
\boxed{
\beta(x)\sim \frac{1}{2x}
+\sum_{k=1}^{\infty}
\frac{(2^{2k}-1)B_{2k}}{2k x^{2k}},
\qquad x\to\infty.
}
\tag{1}
\]

Define

\[
c_k=\frac{(2^{2k}-1)B_{2k}}{2k}.
\]

The first five coefficients are

\[
\begin{aligned}
c_1&=\frac14,\\
c_2&=-\frac18,\\
c_3&=\frac14,\\
c_4&=-\frac{17}{16},\\
c_5&=\frac{31}{4}.
\end{aligned}
\]

Thus the expansion begins

\[
\boxed{
\beta(x)\sim
\frac{1}{2x}
+\frac{1}{4x^2}
-\frac{1}{8x^4}
+\frac{1}{4x^6}
-\frac{17}{16x^8}
+\frac{31}{4x^{10}}
+\cdots.
}
\tag{2}
\]

There are no odd inverse powers beyond the leading term.

## 4. Analytical method in the source

The paper uses the integral representation

\[
G(x)=2\int_0^\infty
\frac{e^{-xt}}{1+e^{-t}}\,dt,
\qquad x>0.
\]

Set

\[
q(t)=\frac{2}{1+e^{-t}}
=1+\tanh\left(\frac{t}{2}\right).
\]

Its Taylor expansion about \(t=0\) is

\[
q(t)=1+
\sum_{k=1}^{\infty}
\frac{2(2^{2k}-1)B_{2k}}{(2k)!}
t^{2k-1},
\qquad |t|<\pi.
\]

Substitution into the Laplace integral, followed by Watson's lemma, yields the asymptotic expansion in Lemma 2.1.

The expansion is asymptotic as \(x\to\infty\). It is not asserted to be a convergent infinite series.

## 5. Exact symbolic coefficient verification

A separate SymPy script was created:

`verification/verify_asymptotic_coefficients.py`

It computes

\[
c_k=\frac{(2^{2k}-1)B_{2k}}{2k}
\]

using exact rational arithmetic.

Result:

| \(k\) | Exact coefficient | Status |
|---:|---:|:---:|
| 1 | \(1/4\) | PASS |
| 2 | \(-1/8\) | PASS |
| 3 | \(1/4\) | PASS |
| 4 | \(-17/16\) | PASS |
| 5 | \(31/4\) | PASS |

**Result: all five coefficients verified exactly.**

## 6. Numerical investigation

A second script was created:

`verification/verify_asymptotic_expansion.py`

At 80 decimal digits, it compares the digamma evaluation of \(\beta(x)\) with the truncated sums

\[
S_N(x)=\frac{1}{2x}
+\sum_{k=1}^{N}\frac{c_k}{x^{2k}},
\]

using the absolute error

\[
E_N(x)=|\beta(x)-S_N(x)|.
\]

The tested arguments were

\[
x=10,\ 20,\ 50,\ 100,\ 200,
\]

and the truncation orders were \(N=1,2,3,4,5\).

The numerical output showed decreasing errors as the truncation order increased, for every tested argument.

Selected results:

| \(x\) | \(E_1(x)\) | \(E_5(x)\) |
|---:|---:|---:|
| 10 | \(1.2259925\times10^{-5}\) | \(7.5024674\times10^{-11}\) |
| 20 | \(7.7738452\times10^{-7}\) | \(2.0295875\times10^{-14}\) |
| 50 | \(1.9984027\times10^{-8}\) | \(3.51574\times10^{-19}\) |
| 100 | \(1.2497501\times10^{-9}\) | \(8.6238765\times10^{-23}\) |
| 200 | \(7.8121094\times10^{-11}\) | \(2.1079318\times10^{-26}\) |

These computations provide numerical evidence consistent with the asymptotic expansion. They do not replace the analytical proof using Watson's lemma.

## 7. Verification status and scope

- Original source formula transcribed and converted to the project's normalization.
- First five coefficients verified exactly.
- Numerical comparisons completed at five positive arguments and five truncation orders.
- The numerical evidence is kept distinct from the analytical result.
- No claim of convergence of the infinite asymptotic series is made.

## 8. Conclusion

Lemma 2.1 provides the asymptotic expansion of Nielsen's beta function through its relation to Bateman's G-function.

The first five correction coefficients have been independently verified exactly, and numerical tests support the accuracy of successive truncations for the tested large positive arguments.

The analytical justification remains the Laplace-integral argument and Watson's lemma given in Mahmoud and Agarwal (2016).

## 9. Graphical illustrations

Two figures were generated using the digamma definition of
Nielsen's beta function and the Bernoulli coefficients.

### Figure 1: Asymptotic approximations

File: `plots/lemma_2_1_asymptotic_approximation.png`

This figure compares the exact function with the truncated
asymptotic approximations S_1, S_2, S_3, and S_5.

The curves illustrate the close agreement between the exact
function and its asymptotic approximations for increasing x.

### Figure 2: Absolute errors

File: `plots/lemma_2_1_asymptotic_errors.png`

This figure displays

E_N(x) = |beta(x) - S_N(x)|,  N = 1, 2, 3, 4, 5,

on a logarithmic vertical scale.

The plotted errors decrease as x increases, and higher-order
truncations give smaller errors over the displayed interval.

These figures provide graphical illustrations of the numerical
behavior. They do not replace the analytical proof of Lemma 2.1.
