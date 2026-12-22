# Nantomah (2019), Corollary 2.4

## 1. Statement

For every \(x>0\),
\[
\boxed{
\frac{1}{4(x+1)^2}+\frac{1}{2x}
<
\beta(x)
<
\frac{1}{2x}+\frac{1}{2x^2}.
}
\tag{12}
\]

Here \(\beta\) denotes Nielsen's beta function.

## 2. Logical dependence

Corollary 2.4 is a direct consequence of Theorem 2.3.
No independent theorem is required.

Theorem 2.3 states that, for \(x>0\) and \(0\le r<s\),
\[
\frac{s-r}{2(x+s)^2}
<
\beta(x+r)-\beta(x+s)
<
\frac{s-r}{(x+r)^2}.
\tag{1}
\]

The recurrence relation for Nielsen's beta function is
\[
\beta(x+1)=\frac{1}{x}-\beta(x),
\qquad x>0.
\tag{2}
\]

## 3. Proof of Corollary 2.4

In Theorem 2.3, choose \(r=0\) and \(s=1\).
Then (1) becomes
\[
\frac{1}{2(x+1)^2}
<
\beta(x)-\beta(x+1)
<
\frac{1}{x^2}.
\tag{3}
\]

By the recurrence relation (2),
\[
\beta(x)-\beta(x+1)
=
2\beta(x)-\frac{1}{x}.
\]

Substituting this identity into (3), we obtain
\[
\frac{1}{2(x+1)^2}
<
2\beta(x)-\frac{1}{x}
<
\frac{1}{x^2}.
\]

Adding \(1/x\) throughout gives
\[
\frac{1}{x}+\frac{1}{2(x+1)^2}
<
2\beta(x)
<
\frac{1}{x}+\frac{1}{x^2}.
\]

Dividing by \(2\), we conclude that
\[
\boxed{
\frac{1}{4(x+1)^2}+\frac{1}{2x}
<
\beta(x)
<
\frac{1}{2x}+\frac{1}{2x^2}.
}
\]

This proves Corollary 2.4 for every \(x>0\).
Both inequalities are strict because the inequalities in Theorem 2.3
are strict.

## 4. Remarks

- The corollary follows directly from Theorem 2.3 with \(r=0\) and
  \(s=1\).
- The recurrence relation converts the difference of two beta-function
  values into an expression involving \(\beta(x)\).
- The proof introduces no additional assumptions.

## 5. Verification status

Analytical derivation from Theorem 2.3: complete.

Independent high-precision numerical verification: pending.

Graphical illustration: pending.
