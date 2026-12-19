# Hegazy et al. (2019), Lemma 4.2 — Numerical Verification

## Source statement

Source: Hegazy et al. (2019), *Journal of Computational Analysis and Applications*, Vol. 27, No. 1, pp. 118–135, Lemma 4.2, printed pp. 128–130.

For \(x>-1\), define

\[
R(x)=\left(e^{2G(x+2)}-1\right)
\left(x^2+2x+\frac43\right)-2x,
\qquad
G(t)=\psi\left(\frac{t+1}{2}\right)-\psi\left(\frac t2\right).
\]

The lemma states that \(R\) is strictly decreasing and convex on \((-1,\infty)\). It then gives, for \(x>0\),

\[
\frac12\ln\left(1+\frac{2x+3}{x^2+2x+\frac43}\right)
<G(x+2)<
\frac12\ln\left(1+\frac{2x+\frac{e^4-16}{12}}{x^2+2x+\frac43}\right).
\tag{23}
\]

**Important correction:** the upper-bound constant in equation (23) is
\(\displaystyle \frac{e^4-16}{12}\), not \(e^{-1}\). The paper states that
both constants \(3\) and \(\frac{e^4-16}{12}\) are best possible.

## Relation to the auxiliary function

Writing \(q(x)=x^2+2x+\frac43\), equation (23) is equivalent to

\[
3<R(x)<\frac{e^4-16}{12},\qquad x>0.
\]

Indeed, exponentiating the two logarithmic inequalities and multiplying by
\(q(x)>0\) gives precisely these inequalities for \(R(x)\).

The endpoint values relevant to sharpness are

\[
R(0)=\frac{e^4-16}{12},
\qquad
\lim_{x\to\infty}R(x)=3.
\]

Thus the upper constant is the right-endpoint limit as \(x\to0^+\), and the
lower constant is the limit as \(x\to\infty\). The script evaluates these
quantities numerically; the endpoint identities/limits require their
analytical justification in a complete proof.

## Derivative formulas used

Set \(g(x)=G(x+2)\). Then

\[
R'(x)=2\left[(q(x)g'(x)+x+1)e^{2g(x)}\right]-2x-4,
\]

\[
R''(x)=2e^{2g(x)}\left[q'(x)g'(x)+q(x)g''(x)+1
+2(q(x)g'(x)+x+1)g'(x)\right]-2.
\]

The script evaluates these using SciPy's digamma and polygamma functions.
It also checks the equivalent inequalities \(3<R(x)<(e^4-16)/12\) on a
finite positive grid.

## Reproduction

Run:

```bash
python verify_lemma_4_2.py
```

The script checks \(R'(x)<0\) and \(R''(x)>0\) at 6000 equally spaced
points on \([-0.99,50]\), and checks the equivalent form of equation (23)
at 6000 points on \([10^{-6},50]\). It writes
`lemma_4_2_verification_results.txt` and regenerates
`lemma_4_2_R_derivatives.png`.

## Verification status and limitation

All reported finite-grid numerical checks pass. They are numerical evidence,
not a rigorous proof of the strict derivative signs for every \(x>-1\), nor
of equation (23) for every \(x>0\). The global monotonicity, convexity, and
sharpness claims remain the analytical claims of the published lemma; a
complete independent proof would require certifying the sign arguments in
the paper's pages 128–130.
