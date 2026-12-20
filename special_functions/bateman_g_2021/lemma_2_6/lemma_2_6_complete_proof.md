# Lemma 2.6 — Bounds for the Hyperbolic Tangent Function

## 1. Statement of the lemma

For \(l,m\in\mathbb N\) and \(x\geq 0\), the paper states

\[
\sum_{k=1}^{2m}
\frac{2^{2k}(2^{2k}-1)B_{2k}}{(2k)!}x^{2k-1}
\leq \tanh x \leq
\sum_{k=1}^{2l-1}
\frac{2^{2k}(2^{2k}-1)B_{2k}}{(2k)!}x^{2k-1}.
\]

For \(x\leq 0\), the inequalities are reversed. Equality holds at \(x=0\).

Here \(B_{2k}\) denotes the Bernoulli number.

Define

\[
P_n(x)=\sum_{k=1}^{n}
\frac{2^{2k}(2^{2k}-1)B_{2k}}{(2k)!}x^{2k-1}.
\]

The claimed inequalities can therefore be written as

\[
P_{2m}(x)\leq \tanh x\leq P_{2l-1}(x),
\qquad x\geq0.
\]

## 2. Analytical proof for positive \(x\)

Introduce the auxiliary polynomial

\[
Q_n(t)=\sum_{k=1}^{n}
\frac{2(2^{2k}-1)B_{2k}}{(2k)!}t^{2k-1}.
\]

The preceding kernel arguments in the proofs of Lemmas 2.3 and 2.4 establish, for \(t>0\),

\[
e^t-1-(1+e^t)Q_{2m}(t)>0
\]

and

\[
(1+e^t)Q_{2l-1}(t)-(e^t-1)>0.
\]

Since \(1+e^t>0\), division gives

\[
Q_{2m}(t)<\frac{e^t-1}{e^t+1}<Q_{2l-1}(t).
\]

Using

\[
\frac{e^t-1}{e^t+1}=\tanh(t/2)
\]

and setting \(t=2x\), we obtain

\[
P_{2m}(x)<\tanh x<P_{2l-1}(x),
\qquad x>0.
\]

Thus the strict inequalities hold for every positive \(x\), which is stronger than the non-strict inequalities in the statement.

## 3. Negative \(x\)

The hyperbolic tangent is odd:

\[
\tanh(-x)=-\tanh x.
\]

Every polynomial \(P_n\) is also odd, because it contains only odd powers:

\[
P_n(-x)=-P_n(x).
\]

Apply the positive-\(x\) result to \(-x>0\):

\[
P_{2m}(-x)<\tanh(-x)<P_{2l-1}(-x).
\]

Multiplying by \(-1\) reverses both inequalities. Consequently,

\[
P_{2m}(x)>\tanh x>P_{2l-1}(x),
\qquad x<0.
\]

This proves the reversed inequalities on the negative half-line.

## 4. Equality at the origin

Since every \(P_n\) has zero constant term,

\[
P_n(0)=0.
\]

Also, \(\tanh 0=0\). Hence equality holds at \(x=0\).

## 5. Convergence remark

For \(|x|<\pi/2\), the Taylor series of the hyperbolic tangent is

\[
\tanh x=
\sum_{k=1}^{\infty}
\frac{2^{2k}(2^{2k}-1)B_{2k}}{(2k)!}x^{2k-1}.
\]

Therefore, within this interval, the corresponding Taylor partial sums converge to \(\tanh x\) as their number of terms tends to infinity.

## 6. Numerical verification record

The following computations were performed at 80-decimal-digit precision.

### 6.1 Bernoulli coefficients

The first 12 coefficients were checked exactly using symbolic arithmetic. All 12 agreed with the Taylor expansion:

\[
\tanh x=x-\frac{x^3}{3}+\frac{2x^5}{15}
-\frac{17x^7}{315}+\frac{62x^9}{2835}
-\frac{1382x^{11}}{155925}+\cdots.
\]

**Result: PASS (12/12).**

### 6.2 Positive half-line

The inequalities were tested at

\[
x\in\{0.01,0.1,0.5,1,1.5,2,3,5,10,20\},
\]

for \(m,l\in\{1,2,3,4\}\).

**Result: PASS (160/160 combinations).**

### 6.3 Negative half-line

The reversed inequalities were tested at

\[
x\in\{-20,-10,-5,-3,-2,-1,-0.5,-0.1,-0.01\},
\]

for \(m,l\in\{1,2,3,4\}\).

**Result: PASS (144/144 combinations).**

### 6.4 Origin

The equality \(P_n(0)=\tanh(0)=0\) was checked.

**Result: PASS.**

These numerical tests support the analytical result; they do not replace the proof.

## 7. Visual verification

The following figures use \(m=l=2\), so that

\[
P_4(x)=x-\frac{x^3}{3}+\frac{2x^5}{15}
-\frac{17x^7}{315},
\]

and

\[
P_3(x)=x-\frac{x^3}{3}+\frac{2x^5}{15}.
\]

- `lemma_2_6_positive_bounds.png`: positive-\(x\) bounds.
- `lemma_2_6_negative_bounds.png`: reversed negative-\(x\) bounds.

The figures illustrate the inequalities and complement, but do not replace, the analytical proof.

## 8. Conclusion

The inequalities in Lemma 2.6 follow from the positivity of the auxiliary kernels established in the preceding lemmas, together with the identity relating the exponential quotient to \(\tanh(t/2)\).

The result is strict for \(x\ne0\), with equality at the origin. The negative-\(x\) case follows from oddness. Exact coefficient checks, high-precision numerical tests, and the two plots provide additional verification.
