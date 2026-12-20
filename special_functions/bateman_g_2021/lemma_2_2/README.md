# Lemma 2.2 — Bounds for Ratios of Bernoulli Numbers

## 1. Source

M. Mahmoud, A. Talat, H. Moustafa, and R. P. Agarwal,
"Completely Monotonic Functions Involving the Bateman's G-Function,"
*Journal of Computational Analysis and Applications*, Vol. 29, No. 5,
2021, pp. 970–986.

Lemma 2.2, page 974.

## 2. Statement of the Lemma

For every integer \(v\geq 2\),

\[
\boxed{
\frac{2^{2v+2}-1}{2^{2v}-1}\pi^2
<
(2v+1)(2v+2)\frac{|B_{2v}|}{|B_{2v+2}|}
<
\frac{2^{2v+2}-1}{2^{2v}-1}(\pi^2+1)
}
\]

where \(B_n\) denotes the Bernoulli numbers.

Define

\[
A_v=\frac{2^{2v+2}-1}{2^{2v}-1}
\]

and

\[
R_v=(2v+1)(2v+2)\frac{|B_{2v}|}{|B_{2v+2}|}.
\]

The required inequality becomes

\[
A_v\pi^2<R_v<A_v(\pi^2+1).
\]

## 3. Analytical Proof

The proof uses the following double inequality quoted in the paper from Qi [36]:

\[
\frac{2^{2v+2}-1}{2^{2v}-1}
\frac{\pi^2}{(2v+1)(2v+2)}
<
\frac{|B_{2v}|}{|B_{2v+2}|}
<
\frac{2^{2v+1}-1}{2^{2v-1}-1}
\frac{\pi^2}{(2v+1)(2v+2)},
\quad v\geq1.
\]

Multiplying by \((2v+1)(2v+2)\), we obtain

\[
A_v\pi^2<R_v<
\frac{2^{2v+1}-1}{2^{2v-1}-1}\pi^2.
\]

It remains to establish

\[
\frac{2^{2v+1}-1}{2^{2v-1}-1}\pi^2
<
A_v(\pi^2+1).
\]

### 3.1 Auxiliary polynomial

Set

\[
x=2^{2v-1}.
\]

The preceding inequality is equivalent to

\[
(\pi^2+1)(8x-1)(x-1)
-\pi^2(4x-1)(2x-1)>0.
\]

Expanding and simplifying gives

\[
f(x)=8x^2-(9+3\pi^2)x+1>0.
\]

The larger root of \(f\) is

\[
\alpha=
\frac{9+3\pi^2+
\sqrt{49+54\pi^2+9\pi^4}}{16}
\approx4.8000603109455524955.
\]

Since \(v\geq2\),

\[
x=2^{2v-1}\geq8>\alpha.
\]

Moreover,

\[
f'(x)=16x-(9+3\pi^2)>0
\]

for \(x\geq8\), and \(f(\alpha)=0\). Hence \(f(x)>0\) for \(x\geq8\).

Consequently,

\[
\frac{2^{2v+1}-1}{2^{2v-1}-1}\pi^2
<
A_v(\pi^2+1).
\]

Combining this with the quoted inequality from Qi proves

\[
\boxed{A_v\pi^2<R_v<A_v(\pi^2+1).}
\]

This completes the proof of Lemma 2.2.

## 4. Numerical Verification

The Python verification script uses SymPy exact rational arithmetic for the Bernoulli numbers and evaluates the gaps to 50 decimal digits.

Test range:

\[
v=2,3,\ldots,30.
\]

The two gaps are defined by

\[
L_v=R_v-A_v\pi^2
\]

and

\[
U_v=A_v(\pi^2+1)-R_v.
\]

The verification checks

\[
L_v>0,\qquad U_v>0
\]

for every tested integer.

### Results

- Number of tested integers: 29.
- Lower inequality: PASS.
- Upper inequality: PASS.
- Auxiliary polynomial checks: PASS.
- All tested inequalities are strict.

At the endpoints:

\[
L_2\approx0.5476615154246938,
\]

\[
L_{30}\approx8.2781240681378166\times10^{-28}.
\]

Also,

\[
U_2\approx3.6523384845753062,
\]

\[
U_{30}\approx4.0000000000000000026.
\]

The numerical results show that the lower gap decreases rapidly, whereas the upper gap approaches \(4\).

**Important:** These computations provide finite-range numerical verification. They do not replace the analytical proof for all integers \(v\geq2\).

## 5. Graphical Results

### 5.1 Normalized Bernoulli ratio

![Normalized ratio](lemma_2_2_normalized_ratio.png)

The graph displays

\[
\frac{R_v}{A_v}
\]

together with the theoretical bounds \(\pi^2\) and \(\pi^2+1\).

### 5.2 Lower and upper inequality gaps

![Inequality gaps](lemma_2_2_inequality_gaps.png)

The logarithmic vertical scale makes the rapid decrease of the lower gap visible.

## 6. Reproducibility

Run the verification script from the repository root:

```bash
source .venv/bin/activate
python special_functions/bateman_g_2021/lemma_2_2/verify_lemma_2_2.py
