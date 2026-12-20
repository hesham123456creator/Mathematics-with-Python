# Verification of Lemma 2.5

## 1. Statement

For positive integers \(l,m\) and \(x>0\), we have

\[
\boxed{
\sum_{k=1}^{2m}
\frac{(2^{2k}-1)B_{2k}}{k x^{2k}}
<
G(x)-\frac1x
<
\sum_{k=1}^{2l-1}
\frac{(2^{2k}-1)B_{2k}}{k x^{2k}}.
}
\]

## 2. Proof of the lower bound

By Lemma 2.3, the function

\[
F_m(x)=G(x)-\frac1x-
\sum_{k=1}^{2m}
\frac{(2^{2k}-1)B_{2k}}{k x^{2k}}
\]

is strictly completely monotonic on \((0,\infty)\).

Taking derivative order zero in the definition of strict complete monotonicity gives

\[
F_m(x)>0,\qquad x>0.
\]

Consequently,

\[
\sum_{k=1}^{2m}
\frac{(2^{2k}-1)B_{2k}}{k x^{2k}}
<
G(x)-\frac1x.
\]

## 3. Proof of the upper bound

By Lemma 2.4, the function

\[
M_l(x)=\frac1x-G(x)+
\sum_{k=1}^{2l-1}
\frac{(2^{2k}-1)B_{2k}}{k x^{2k}}
\]

is strictly completely monotonic on \((0,\infty)\).

Taking derivative order zero gives

\[
M_l(x)>0,\qquad x>0.
\]

Rearranging,

\[
G(x)-\frac1x
<
\sum_{k=1}^{2l-1}
\frac{(2^{2k}-1)B_{2k}}{k x^{2k}}.
\]

## 4. Conclusion

Combining the lower and upper bounds proves

\[
\boxed{
\sum_{k=1}^{2m}
\frac{(2^{2k}-1)B_{2k}}{k x^{2k}}
<
G(x)-\frac1x
<
\sum_{k=1}^{2l-1}
\frac{(2^{2k}-1)B_{2k}}{k x^{2k}}
}
\]

for all \(l,m\in\mathbb N\) and \(x>0\).

Thus Lemma 2.5 follows directly from Lemmas 2.3 and 2.4. No additional estimates are required.

**Verification status:** Analytical proof complete.
