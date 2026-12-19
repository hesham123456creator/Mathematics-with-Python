# Hegazy et al. (2019), Lemma 3.3

## 1. Statement

Let \(G\) denote Bateman's G-function. Lemma 3.3 of Hegazy et al.
(2019) gives the following inequalities.

### Part 1

For every \(x>0\),
\[
\ln\left(1+\frac{1}{x+\sqrt{2/3}}\right)
+\frac{1+\sqrt{2/3}}{x(x+1)}
<G(x).
\]

For every \(x>\sqrt{2/3}\),
\[
G(x)<
\ln\left(1+\frac{1}{x-\sqrt{2/3}}\right)
+\frac{1-\sqrt{2/3}}{x(x+1)}.
\]

### Part 2

For every \(x>0\),
\[
G(x)<\ln\left(1+\frac{1}{x+a}\right)
+\frac{1+a}{x(x+c)},
\]
where \(a,b,c\) are the constants defined in equation (17) of
Hegazy et al. (2019), with \(b=a+1\).

## 2. Direct deduction from Lemma 3.2

The three differences in the inequalities above are precisely the
functions defined in Lemma 3.2:

\[
L_3(x)=G(x)-
\ln\left(1+\frac{1}{x+\sqrt{2/3}}\right)
-\frac{1+\sqrt{2/3}}{x(x+1)},
\]

\[
L_2(x)=
\ln\left(1+\frac{1}{x-\sqrt{2/3}}\right)
+\frac{1-\sqrt{2/3}}{x(x+1)}-G(x),
\]

and
\[
L_1(x)=
\ln\left(1+\frac{1}{x+a}\right)
+\frac{1+a}{x(x+c)}-G(x).
\]

By Lemma 3.2, \(L_3(x)>0\) for \(x>0\),
\(L_2(x)>0\) for \(x>\sqrt{2/3}\), and
\(L_1(x)>0\) for \(x>0\).

These three positivity statements immediately yield the inequalities
of Lemma 3.3 on their respective domains.

Thus Lemma 3.3 follows directly from Lemma 3.2.

## 3. Numerical verification

The script `verify_lemma_3_3.py` evaluates
\[
G(x)=\psi\left(\frac{x+1}{2}\right)
-\psi\left(\frac{x}{2}\right)
\]
using high-precision arithmetic and tests the three positive
differences on 500 logarithmically spaced points in each domain.

The reported minimum sampled gaps were:

| Inequality | Minimum sampled gap |
|---|---:|
| Part 1, lower bound | \(5.2412146663\times10^{-9}\) |
| Part 1, upper bound | \(5.4319537299\times10^{-9}\) |
| Part 2, upper bound | \(3.7022341663\times10^{-11}\) |

All three numerical tests passed.

The graph is saved as
`lemma_3_3_verification.png`.

These numerical checks support the result but are not a replacement
for the analytical deduction from Lemma 3.2.

## 4. Conclusion

Lemma 3.3 is an immediate consequence of the complete monotonicity
and positivity results established in Lemma 3.2, with the domains
preserved exactly as stated in the original paper.
