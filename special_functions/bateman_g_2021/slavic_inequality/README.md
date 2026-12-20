# Slavić's Inequality: Analytical Proof and Computational Verification

## 1. Objective

This project studies Slavić's inequality presented in Section 3.1, equation (43), of the following paper:

**"Completely monotonic functions involving the Bateman's G-function" (2021), Journal of Computational Analysis and Applications, Volume 29, No. 5, pp. 970–986.**

The objective is to provide a detailed analytical proof, verify the identities and coefficients computationally, and prepare graphical illustrations of the resulting bounds.

For \(x>0\) and \(l,m\in\mathbb N\), Slavić's inequality is

\[
\boxed{
\begin{aligned}
&\frac{1}{\sqrt{x}}\exp\left(
\sum_{k=1}^{2l-1}
\frac{(1-2^{-2k})B_{2k}}
{k(1-2k)x^{2k-1}}
\right)\\
&\qquad <
\frac{\Gamma(x+\frac12)}{\Gamma(x+1)}
\\
&\qquad <
\frac{1}{\sqrt{x}}\exp\left(
\sum_{k=1}^{2m}
\frac{(1-2^{-2k})B_{2k}}
{k(1-2k)x^{2k-1}}
\right).
\end{aligned}
}
\tag{1.1}
\]

Here \(B_{2k}\) denotes the Bernoulli numbers.

---

## 2. Bateman's G-function and the key inequality

The Bateman G-function is defined by

\[
G(t)=
\psi\left(\frac{t+1}{2}\right)
-
\psi\left(\frac{t}{2}\right),
\]

where \(\psi\) denotes the digamma function.

The paper's Lemma 2.5, equation (29), states that, for \(x>0\) and \(l,m\in\mathbb N\),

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
\tag{2.1}
\]

Replacing \(x\) by \(2x\), we obtain

\[
\boxed{
\sum_{k=1}^{2m}\frac{c_k}{x^{2k}}
<
G(2x)-\frac1{2x}
<
\sum_{k=1}^{2l-1}\frac{c_k}{x^{2k}},
}
\tag{2.2}
\]

where

\[
\boxed{
c_k=\frac{(1-2^{-2k})B_{2k}}{k}.
}
\tag{2.3}
\]

Indeed,

\[
\frac{(2^{2k}-1)B_{2k}}{k(2x)^{2k}}
=
\frac{(1-2^{-2k})B_{2k}}{kx^{2k}}.
\]

---

## 3. Digamma identity and logarithmic derivative

By the definition of the Bateman G-function,

\[
G(2x)
=
\psi\left(x+\frac12\right)-\psi(x).
\]

Consequently,

\[
G(2x)-\frac1{2x}
=
\psi\left(x+\frac12\right)
-\psi(x)-\frac1{2x}.
\tag{3.1}
\]

The digamma recurrence is

\[
\psi(x+1)=\psi(x)+\frac1x.
\]

Therefore, an equivalent expression is

\[
G(2x)-\frac1{2x}
=
\psi\left(x+\frac12\right)
-\psi(x+1)+\frac1{2x}.
\tag{3.2}
\]

Define

\[
R(x)=\frac{\Gamma(x+\frac12)}{\Gamma(x+1)}.
\]

Using the identity

\[
\frac{d}{dx}\log\Gamma(x)=\psi(x),
\]

we have

\[
\begin{aligned}
\frac{d}{dx}\log(R(x)\sqrt{x})
&=
\frac{d}{dx}
\left[
\log\Gamma\left(x+\frac12\right)
-\log\Gamma(x+1)
+\frac12\log x
\right]\\
&=
\psi\left(x+\frac12\right)
-\psi(x+1)+\frac1{2x}\\
&=
G(2x)-\frac1{2x}.
\end{aligned}
\]

Thus,

\[
\boxed{
\frac{d}{dx}\log\left(
\frac{\Gamma(x+\frac12)}{\Gamma(x+1)}
\sqrt{x}
\right)
=
G(2x)-\frac1{2x}.
}
\tag{3.3}
\]

This identity is essential for the proof.

---

## 4. Construction of the auxiliary functions

For \(l,m\in\mathbb N\), define

\[
\boxed{
S_L(x)=
\frac{\Gamma(x+\frac12)}{\Gamma(x+1)}
\sqrt{x}
\exp\left(
\sum_{k=1}^{2l-1}
\frac{c_k}{(2k-1)x^{2k-1}}
\right)
}
\tag{4.1}
\]

and

\[
\boxed{
S_U(x)=
\frac{\Gamma(x+\frac12)}{\Gamma(x+1)}
\sqrt{x}
\exp\left(
\sum_{k=1}^{2m}
\frac{c_k}{(2k-1)x^{2k-1}}
\right).
}
\tag{4.2}
\]

For each \(k\),

\[
\frac{d}{dx}
\left[
\frac{c_k}{(2k-1)x^{2k-1}}
\right]
=
-\frac{c_k}{x^{2k}}.
\tag{4.3}
\]

Using (3.3), the logarithmic derivative of \(S_L\) is

\[
\boxed{
\frac{S_L'(x)}{S_L(x)}
=
G(2x)-\frac1{2x}
-
\sum_{k=1}^{2l-1}\frac{c_k}{x^{2k}}.
}
\tag{4.4}
\]

By the upper inequality in (2.2),

\[
G(2x)-\frac1{2x}
<
\sum_{k=1}^{2l-1}\frac{c_k}{x^{2k}}.
\]

Hence,

\[
\boxed{S_L'(x)<0,\qquad x>0.}
\tag{4.5}
\]

Similarly,

\[
\boxed{
\frac{S_U'(x)}{S_U(x)}
=
G(2x)-\frac1{2x}
-
\sum_{k=1}^{2m}\frac{c_k}{x^{2k}}.
}
\tag{4.6}
\]

By the lower inequality in (2.2),

\[
G(2x)-\frac1{2x}
>
\sum_{k=1}^{2m}\frac{c_k}{x^{2k}}.
\]

Therefore,

\[
\boxed{S_U'(x)>0,\qquad x>0.}
\tag{4.7}
\]

We conclude that

- \(S_L\) is strictly decreasing on \((0,\infty)\).
- \(S_U\) is strictly increasing on \((0,\infty)\).

---

## 5. Limiting values of the auxiliary functions

We use the gamma-ratio asymptotic formula

\[
\frac{\Gamma(x+a)}{\Gamma(x+b)}
=
x^{a-b}
\left[
1+\frac{(a-b)(a+b-1)}{2x}
+O(x^{-2})
\right],
\qquad x\to\infty.
\]

Taking \(a=\frac12\) and \(b=1\), we obtain

\[
\frac{\Gamma(x+\frac12)}{\Gamma(x+1)}
=
x^{-1/2}
\left(
1-\frac1{8x}+O(x^{-2})
\right).
\tag{5.1}
\]

Consequently,

\[
\lim_{x\to\infty}
\frac{\Gamma(x+\frac12)}{\Gamma(x+1)}
\sqrt{x}
=1.
\tag{5.2}
\]

For any fixed positive integer \(N\),

\[
\sum_{k=1}^{N}
\frac{c_k}{(2k-1)x^{2k-1}}
=O(x^{-1}),
\qquad x\to\infty.
\]

It follows that

\[
\lim_{x\to\infty}
\exp\left(
\sum_{k=1}^{N}
\frac{c_k}{(2k-1)x^{2k-1}}
\right)=1.
\tag{5.3}
\]

Combining (5.2) and (5.3), we obtain

\[
\boxed{
\lim_{x\to\infty}S_L(x)
=
\lim_{x\to\infty}S_U(x)=1.
}
\tag{5.4}
\]

---

## 6. Completion of the analytical proof

Since \(S_L\) is strictly decreasing and tends to \(1\) as \(x\to\infty\),

\[
\boxed{S_L(x)>1,\qquad x>0.}
\tag{6.1}
\]

Since \(S_U\) is strictly increasing and tends to \(1\) as \(x\to\infty\),

\[
\boxed{S_U(x)<1,\qquad x>0.}
\tag{6.2}
\]

From (4.1) and (6.1),

\[
\frac{\Gamma(x+\frac12)}{\Gamma(x+1)}
\sqrt{x}
\exp\left(
\sum_{k=1}^{2l-1}
\frac{c_k}{(2k-1)x^{2k-1}}
\right)>1.
\]

Dividing by the positive exponential factor and by \(\sqrt{x}\), we obtain

\[
\frac{\Gamma(x+\frac12)}{\Gamma(x+1)}
>
\frac1{\sqrt{x}}
\exp\left(
-\sum_{k=1}^{2l-1}
\frac{c_k}{(2k-1)x^{2k-1}}
\right).
\tag{6.3}
\]

Similarly, from (4.2) and (6.2),

\[
\frac{\Gamma(x+\frac12)}{\Gamma(x+1)}
<
\frac1{\sqrt{x}}
\exp\left(
-\sum_{k=1}^{2m}
\frac{c_k}{(2k-1)x^{2k-1}}
\right).
\tag{6.4}
\]

Now, by (2.3),

\[
-\frac{c_k}{2k-1}
=
-\frac{(1-2^{-2k})B_{2k}}{k(2k-1)}
=
\frac{(1-2^{-2k})B_{2k}}{k(1-2k)}.
\tag{6.5}
\]

Substituting (6.5) into (6.3) and (6.4), we finally obtain

\[
\boxed{
\begin{aligned}
&\frac{1}{\sqrt{x}}\exp\left(
\sum_{k=1}^{2l-1}
\frac{(1-2^{-2k})B_{2k}}
{k(1-2k)x^{2k-1}}
\right)\\
&\qquad <
\frac{\Gamma(x+\frac12)}{\Gamma(x+1)}
\\
&\qquad <
\frac{1}{\sqrt{x}}\exp\left(
\sum_{k=1}^{2m}
\frac{(1-2^{-2k})B_{2k}}
{k(1-2k)x^{2k-1}}
\right).
\end{aligned}
}
\tag{6.6}
\]

This is precisely Slavić's inequality (43).

\[
\boxed{\text{The analytical proof is complete.}}
\]

---

## 7. Computational verification

Four Python scripts have been prepared to check the principal identities and coefficients used in the proof.

| Script | Purpose |
|---|---|
| `verify_digamma_identity.py` | Verification of the digamma–Bateman identity |
| `verify_bernoulli_coefficients.py` | Exact computation of Bernoulli coefficients |
| `verify_derivative_signs.py` | Numerical checks of the auxiliary derivative signs |
| `verify_gamma_ratio_limit.py` | Numerical verification of the gamma-ratio asymptotics |

### 7.1 Digamma identity

The identity

\[
G(2x)-\frac1{2x}
=
\psi\left(x+\frac12\right)-\psi(x)-\frac1{2x}
\]

was tested using mpmath at 80 decimal digits.

Nine positive test points were used:

\[
0.01,\ 0.1,\ 0.5,\ 1,\ 2,\ 5,\ 10,\ 50,\ 100.
\]

Recorded maximum residual:

\[
\boxed{0.0}
\]

Result: **PASS**.

The analytical identity itself follows directly from the definition of \(G\).

### 7.2 Bernoulli coefficients

The coefficients

\[
c_k=\frac{(1-2^{-2k})B_{2k}}{k}
\]

were calculated using exact rational arithmetic in SymPy.

The first ten coefficients are:

| \(k\) | \(c_k\) |
|---:|---:|
| 1 | \(1/8\) |
| 2 | \(-1/64\) |
| 3 | \(1/128\) |
| 4 | \(-17/2048\) |
| 5 | \(31/2048\) |
| 6 | \(-691/16384\) |
| 7 | \(5461/32768\) |
| 8 | \(-929569/1048576\) |
| 9 | \(3202291/524288\) |
| 10 | \(-221930581/4194304\) |

Result: **PASS**.

### 7.3 Auxiliary derivative signs

The logarithmic derivatives of \(S_L\) and \(S_U\) were evaluated at six positive test points:

\[
0.5,\ 1,\ 2,\ 5,\ 10,\ 20.
\]

Three truncation orders were considered.

Recorded results:

- 18 lower-function derivative tests: negative.
- 18 upper-function derivative tests: positive.
- Total: 36 tests.

Result: **PASS**.

These finite numerical tests are consistency checks. The rigorous signs for every \(x>0\) follow from the analytical inequalities in Lemma 2.5.

### 7.4 Gamma-ratio asymptotics

Define

\[
Q(x)=
\sqrt{x}\frac{\Gamma(x+\frac12)}{\Gamma(x+1)}.
\]

The asymptotic expansion predicts

\[
Q(x)=1-\frac1{8x}+O(x^{-2}).
\]

Thus,

\[
\lim_{x\to\infty}Q(x)=1
\]

and

\[
\lim_{x\to\infty}x(Q(x)-1)=-\frac18.
\]

The numerical results were consistent with these limits.

| \(x\) | \(x(Q(x)-1)\) |
|---:|---:|
| 10 | -0.12417071173843655806 |
| 100 | -0.12492138737481789389 |
| 1000 | -0.124992182617829891 |
| 10000 | -0.12499921870117251602 |
| 100000 | -0.12499992187451171939 |

Result: **PASS**.

---

## 8. Mathematical conclusion

The proof establishes Slavić's inequality for every \(x>0\) and every pair of positive integers \(l,m\).

The essential ingredients are:

1. The Bateman G-function inequality from Lemma 2.5.
2. The exact logarithmic derivative identity involving the gamma ratio.
3. The construction of two auxiliary functions with opposite monotonicity.
4. The gamma-ratio asymptotic formula.
5. The limiting value \(1\) of both auxiliary functions.

The computational scripts independently check the algebraic identities, Bernoulli coefficients, derivative signs at selected points, and asymptotic behavior.

The analytical proof, rather than the finite numerical tests, establishes the global inequality.

---

## 9. Next steps

1. Develop a plotting script for the gamma ratio and its lower and upper bounds.
2. Compare several truncation orders.
3. Plot the absolute and relative errors of the two bounds.
4. Check numerically that the lower bound remains below the gamma ratio and the gamma ratio remains below the upper bound.
5. Save the plots and document their parameters.
6. Run all verification scripts again and preserve their outputs.
7. Commit the completed project to Git.

---

## 10. Primary reference

*Completely monotonic functions involving the Bateman's G-function* (2021), Journal of Computational Analysis and Applications, Volume 29, No. 5, pp. 970–986.

Relevant source results:

- Lemma 2.5, equation (29).
- Section 3.1, Slavić's inequality, equation (43).
- Gamma-ratio asymptotic formula, equation (44).
