# Analytical Proof of Theorem 2.2

## 1. Statement of the theorem

Let \(\beta\) denote Nielsen's beta function, defined for \(t>0\) by

\[
\beta(t)=\int_0^\infty
\frac{e^{-tu}}{1+e^{-u}}\,du.
\]

We aim to prove that, for \(s\geq1\) and \(0<x<1\),

\[
\boxed{
\frac{s(1-\ln 2)^s}{1-s\beta(s)}
\leq
\frac{\beta(x+1)^s}{\beta(sx+1)}
\leq
(\ln 2)^{s-1}.
}
\]

For \(s=1\), equality holds throughout. For \(s>1\), both inequalities are strict.

## 2. Differentiability of Nielsen's beta function

For \(t>0\), differentiation under the integral sign gives

\[
\beta'(t)=-
\int_0^\infty
\frac{u e^{-tu}}{1+e^{-u}}\,du
\]

and

\[
\beta''(t)=
\int_0^\infty
\frac{u^2e^{-tu}}{1+e^{-u}}\,du.
\]

These differentiations are justified by dominated convergence. Indeed, on any compact interval \(a\leq t\leq b\), where \(a>0\), the absolute values of the first two differentiated integrands are bounded respectively by

\[
u e^{-au}
\quad\text{and}\quad
u^2e^{-au},
\]

both of which are integrable on \((0,\infty)\).

Thus, \(\beta\) is twice continuously differentiable on \((0,\infty)\).

Moreover, the integral representation shows that

\[
\beta(t)>0,\qquad t>0.
\]

## 3. Strict log-convexity of \(\beta\)

Define

\[
q(t)=\frac{\beta'(t)}{\beta(t)},
\qquad t>0.
\]

Differentiating,

\[
q'(t)=
\frac{\beta(t)\beta''(t)-\beta'(t)^2}
{\beta(t)^2}.
\]

We prove that the numerator is strictly positive.

Put

\[
w_t(u)=\frac{e^{-tu}}{1+e^{-u}}.
\]

Then

\[
\beta(t)=\int_0^\infty w_t(u)\,du,
\]

\[
-\beta'(t)=\int_0^\infty u w_t(u)\,du,
\]

and

\[
\beta''(t)=\int_0^\infty u^2w_t(u)\,du.
\]

By the Cauchy–Schwarz inequality,

\[
\left(\int_0^\infty u w_t(u)\,du\right)^2
\leq
\left(\int_0^\infty w_t(u)\,du\right)
\left(\int_0^\infty u^2w_t(u)\,du\right).
\]

The inequality is strict because \(u\) is not constant almost everywhere with respect to the positive measure \(w_t(u)\,du\).

Therefore,

\[
\beta(t)\beta''(t)-\beta'(t)^2>0.
\]

Since \(\beta(t)>0\), it follows that

\[
\boxed{
q'(t)>0,\qquad t>0.
}
\]

Hence \(q\) is strictly increasing on \((0,\infty)\). Equivalently, \(\beta\) is strictly log-convex.

## 4. Monotonicity of the auxiliary function

For fixed \(s\geq1\), define

\[
\alpha(x)=
\frac{\beta(x+1)^s}{\beta(sx+1)},
\qquad 0<x<1.
\]

Taking logarithms,

\[
\ln\alpha(x)
=s\ln\beta(x+1)-\ln\beta(sx+1).
\]

Differentiating,

\[
\frac{\alpha'(x)}{\alpha(x)}
=
s\frac{\beta'(x+1)}{\beta(x+1)}
-
s\frac{\beta'(sx+1)}{\beta(sx+1)}.
\]

Thus,

\[
\frac{\alpha'(x)}{\alpha(x)}
=
s\left[q(x+1)-q(sx+1)\right].
\]

Suppose \(s>1\). For \(0<x<1\),

\[
x+1<sx+1.
\]

Since \(q\) is strictly increasing,

\[
q(x+1)<q(sx+1).
\]

Consequently,

\[
\frac{\alpha'(x)}{\alpha(x)}<0.
\]

Because \(\alpha(x)>0\), we obtain

\[
\boxed{
\alpha'(x)<0,\qquad 0<x<1,\quad s>1.
}
\]

Therefore, \(\alpha\) is strictly decreasing on \((0,1)\).

## 5. Evaluation of the endpoint limits

### Left endpoint

By continuity of \(\beta\),

\[
\begin{aligned}
\lim_{x\to0^+}\alpha(x)
&=
\frac{\beta(1)^s}{\beta(1)}\\
&=\beta(1)^{s-1}.
\end{aligned}
\]

Since

\[
\beta(1)=\int_0^\infty\frac{e^{-u}}{1+e^{-u}}\,du
=\ln2,
\]

we obtain

\[
\boxed{
\lim_{x\to0^+}\alpha(x)
=(\ln2)^{s-1}.
}
\]

### Right endpoint

Using the recurrence relation

\[
\beta(t+1)=\frac1t-\beta(t),
\qquad t>0,
\]

we have

\[
\beta(2)=1-\beta(1)=1-\ln2
\]

and

\[
\beta(s+1)=\frac1s-\beta(s).
\]

Therefore,

\[
\begin{aligned}
\lim_{x\to1^-}\alpha(x)
&=
\frac{\beta(2)^s}{\beta(s+1)}\\
&=
\frac{(1-\ln2)^s}{\frac1s-\beta(s)}\\
&=
\boxed{
\frac{s(1-\ln2)^s}{1-s\beta(s)}.
}
\end{aligned}
\]

The denominator is positive because

\[
1-s\beta(s)=s\beta(s+1)>0.
\]

## 6. Completion of the proof

For \(s>1\), the function \(\alpha\) is strictly decreasing on \((0,1)\).

Hence, for every \(0<x<1\),

\[
\lim_{x\to1^-}\alpha(x)
<
\alpha(x)
<
\lim_{x\to0^+}\alpha(x).
\]

Substituting the endpoint limits gives

\[
\boxed{
\frac{s(1-\ln2)^s}{1-s\beta(s)}
<
\frac{\beta(x+1)^s}{\beta(sx+1)}
<
(\ln2)^{s-1}.
}
\]

This proves the required inequality for \(s>1\).

If \(s=1\), then

\[
\alpha(x)=\frac{\beta(x+1)}{\beta(x+1)}=1,
\]

and both bounds are equal to \(1\). Thus equality holds throughout.

The proof is complete.

\[
\boxed{\text{Theorem 2.2 is proved.}}
\]

## 7. Remarks

1. The essential ingredient is the strict log-convexity of Nielsen's beta function.
2. The strict Cauchy–Schwarz inequality establishes this property directly from the integral representation.
3. The inequalities are strict for \(s>1\) and \(0<x<1\).
4. The endpoint expressions are limiting values and are not attained inside the open interval.
5. Numerical verification and graphical illustrations will be documented separately as supplementary evidence; they do not replace the analytical proof.
