# Lemma 2.13 — Bateman G-function (2021)

## Statement

For every \(x\geq 0\),
\[
\tanh x\geq \frac{1}{\sqrt{2}}\sin(\sqrt{2}x),
\]
with equality if and only if \(x=0\).

## Analytical proof

Define
\[
\lambda(t)=\tanh(t/2)-\frac{1}{\sqrt{2}}\sin(t/\sqrt{2}).
\]

The positivity result established in the verification of Lemma 2.11 states that
\[
\lambda(t)>0\qquad(t>0).
\]

Setting \(t=2x\), we obtain
\[
\tanh x-\frac{1}{\sqrt{2}}\sin(\sqrt{2}x)
=\lambda(2x)>0,\qquad x>0.
\]

At \(x=0\), both sides of the proposed inequality are zero. Therefore,
\[
\boxed{\tanh x\geq \frac{1}{\sqrt{2}}\sin(\sqrt{2}x),
\quad x\geq0,}
\]
and equality holds precisely at \(x=0\).

This completes the analytical proof.

## Verification strategy

The computational verification will:

1. Check the exact substitution connecting the inequality to the kernel in Lemma 2.11.
2. Confirm equality at the origin symbolically.
3. Test strict positivity at selected positive points using high-precision arithmetic.
4. Plot the difference
   \[
   D(x)=\tanh x-\frac{1}{\sqrt{2}}\sin(\sqrt{2}x).
   \]

Numerical tests and plots are supplementary evidence; the analytical proof above establishes the result globally.

## Files

- `README.md` — theorem and analytical proof.
- `verify_lemma_2_13.py` — symbolic and high-precision verification.
- `plot_verification.py` — graphical verification.
- `inequality_verification.png` — plot of the difference.

## Relation to Lemma 2.11

The proof depends on the strict positivity of the kernel established in the separate Lemma 2.11 project. That result is referenced rather than reproved here.
