
# Lemma 4.4 — Hegazy et al. (2019)

## 1. Source and statement

This folder contains a numerical verification of Lemma 4.4
from Hegazy et al. (2019), *Journal of Computational Analysis
and Applications*, Volume 27, Number 1, pages 118–135.

For every \(x>0\), the lemma states that

\[
\frac{(x+\alpha)e^{-2G(x+2)}-(x+1)}
{x^2+2x+\frac43}
<
G'(x+2)
<
\frac{(x+2)e^{-2G(x+2)}-(x+1)}
{x^2+2x+\frac43},
\]

where

\[
G(t)=
\psi\left(\frac{t+1}{2}\right)
-
\psi\left(\frac{t}{2}\right),
\]

and

\[
\alpha=\frac{(2\pi^2-15)e^4}{144}.
\]

Both constants are claimed to be best possible.

## 2. Auxiliary function and analytical argument

The source introduces

\[
R(x)=
\left(e^{2G(x+2)}-1\right)
\left(x^2+2x+\frac43\right)-2x.
\]

Its proof establishes that \(R\) is convex on
\((-1,\infty)\). Consequently, \(R'\) is increasing.

The endpoint and limiting values used in the proof are

\[
R'(0)=\frac{(2\pi^2-15)e^4}{72}-4,
\qquad
\lim_{x\to\infty}R'(x)=0.
\]

Thus, for \(x>0\),

\[
R'(0)<R'(x)<0.
\]

Differentiating the auxiliary function gives

\[
R'(x)=
2e^{2G(x+2)}G'(x+2)
\left(x^2+2x+\frac43\right)
+
2(x+1)(e^{2G(x+2)}-1)-2.
\]

Rearranging the derivative inequality yields the two
bounds in Lemma 4.4.

The convexity argument above is the analytical proof
reported by the source. The numerical script in this
folder checks identities and tests the inequalities;
it does not replace that proof.

## 3. Endpoint values and lower sharpness

At \(x=0\),

\[
G(2)=2-2\ln 2,
\qquad
G'(2)=\frac{\pi^2}{6}-2.
\]

Also,

\[
R(0)=\frac{e^4-16}{12},
\]

and

\[
R'(0)=\frac{(2\pi^2-15)e^4}{72}-4.
\]

Using

\[
e^{-2G(2)}=\frac{16}{e^4},
\]

the limiting lower bound becomes

\[
\frac{\alpha e^{-2G(2)}-1}{4/3}
=
\frac{\pi^2}{6}-2
=
G'(2).
\]

Therefore, the lower constant \(\alpha\) is sharp
in the limiting sense as \(x\to0^+\).

## 4. Upper sharpness

For a general upper constant \(\beta\), define

\[
U_\beta(x)=
\frac{(x+\beta)e^{-2G(x+2)}-(x+1)}
{x^2+2x+\frac43}.
\]

The asymptotic expansion gives

\[
U_\beta(x)-G'(x+2)
=
\frac{\beta-2}{x^2}
+
\frac{8-4\beta}{x^3}
+
O(x^{-4}).
\]

If \(\beta<2\), the leading term is negative for
sufficiently large \(x\). Hence such a value cannot
provide the upper inequality for all \(x>0\).

Thus \(\beta=2\) is the smallest possible upper
constant.

## 5. Numerical verification

The script `verify_lemma_4_4.py` uses:

- Python
- NumPy
- SciPy
- mpmath
- Matplotlib

The high-precision calculations use 80 decimal digits.

### Verification results

- Endpoint identities: PASS.
- Lower endpoint sharpness: PASS.
- Analytic derivative identity for \(R'(x)\): PASS.
- Lower inequality: PASS at all 800 test points.
- Upper inequality: PASS at all 800 test points.
- High-precision checks: PASS at the selected test points.

The double-precision test grid covers

\[
10^{-6}\le x\le100.
\]

Additional high-precision checks include \(x=1000\).

The smallest computed lower margin was approximately

\[
1.10987\times10^{-7},
\]

and the smallest computed upper margin was approximately

\[
9.78276\times10^{-13}.
\]

These are numerical checks, not interval-arithmetic
certificates over the entire positive real axis.

## 6. Figures

### Bounds

![Lemma 4.4 bounds](lemma_4_4_bounds.png)

### Positive margins

![Lemma 4.4 margins](lemma_4_4_margins.png)

## 7. Files

| File | Description |
|---|---|
| `verify_lemma_4_4.py` | Numerical verification script |
| `lemma_4_4_verification_results.txt` | Verification output |
| `lemma_4_4_bounds.png` | Plot of the function and its bounds |
| `lemma_4_4_margins.png` | Plot of the two positive margins |
| `README.md` | Mathematical documentation |

## 8. Conclusion

The endpoint identities, derivative identity, numerical
inequalities, and asymptotic sharpness analysis are
consistent with Lemma 4.4 of Hegazy et al. (2019).

The analytical proof relies on the convexity of the
auxiliary function \(R\), as established in the source.
