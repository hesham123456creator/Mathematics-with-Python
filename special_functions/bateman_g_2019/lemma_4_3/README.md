# Hegazy et al. (2019) — Lemma 4.3

## 1. Source

Ahmed Hegazy et al., *Journal of Computational Analysis and
Applications*, Volume 27, Number 1 (2019), Lemma 4.3,
printed page 131.

This directory contains a numerical verification and documentation
of Lemma 4.3, together with a graph of its auxiliary function.

## 2. Definitions

The function used in the paper is

\[
G(t)=\psi\left(\frac{t+1}{2}\right)
-\psi\left(\frac{t}{2}\right),
\]

where \(\psi\) denotes the digamma function.

For \(x>-1\), define

\[
R(x)=
\left(e^{2G(x+2)}-1\right)
\left(x^2+2x+\frac43\right)-2x.
\]

The auxiliary function in Lemma 4.3 is

\[
f(x)=R(x+2)-R(x),\qquad x\geq0.
\]

The constants are

\[
a=\frac{7e^{10/3}-e^4}{12},
\qquad b=12.
\]

Also define

\[
D(x)=
\left(x^2+6x+\frac{28}{3}\right)
e^{-\frac{4}{(x+2)(x+3)}}
-\left(x^2+2x+\frac43\right).
\]

## 3. Statement of Lemma 4.3

For every \(x\geq0\),

\[
\frac12\ln\left(\frac{4x+a}{D(x)}\right)
\leq G(x+2)
<
\frac12\ln\left(\frac{4x+12}{D(x)}\right).
\]

The constants \(a\) and \(12\) are best possible.

## 4. Analytical proof

### 4.1 Convexity and limiting behavior

The preceding argument in the paper establishes that

\[
R''(x)>0,\qquad x>-1,
\]

so \(R\) is strictly convex on \((-1,\infty)\).

The paper also establishes

\[
\lim_{x\to\infty}R(x)=3.
\]

Consequently,

\[
f'(x)=R'(x+2)-R'(x)\geq0,
\]

because the derivative of a differentiable convex function is
increasing. Hence \(f\) is increasing.

Furthermore,

\[
\lim_{x\to\infty}f(x)
=
\lim_{x\to\infty}[R(x+2)-R(x)]
=3-3=0.
\]

### 4.2 Endpoint value

The exact digamma identities give

\[
G(2)=2-2\ln2,
\]

and

\[
G(4)=\frac53-2\ln2.
\]

Substitution into the definition of \(R\) yields

\[
R(0)=\frac{e^4-16}{12},
\]

and

\[
R(2)=\frac{7e^{10/3}-160}{12}.
\]

Therefore,

\[
\begin{aligned}
f(0)
&=R(2)-R(0)\\
&=\frac{7e^{10/3}-e^4}{12}-12\\
&=a-12.
\end{aligned}
\]

Since \(f\) is increasing and tends to zero,

\[
\boxed{a-12\leq f(x)<0,\qquad x\geq0.}
\]

### 4.3 Transformation into the logarithmic inequality

Using the recurrence relation for the digamma function,

\[
G(x+4)=G(x+2)
-\frac{2}{(x+2)(x+3)},
\]

we obtain

\[
\begin{aligned}
f(x)
={}&e^{2G(x+2)}
\left[
\left(x^2+6x+\frac{28}{3}\right)
e^{-\frac4{(x+2)(x+3)}}
-\left(x^2+2x+\frac43\right)
\right]\\
&-4x-12.
\end{aligned}
\]

Thus

\[
f(x)+12=e^{2G(x+2)}D(x)-4x.
\]

The auxiliary-function inequality becomes

\[
a\leq e^{2G(x+2)}D(x)-4x<12.
\]

Equivalently,

\[
4x+a\leq e^{2G(x+2)}D(x)<4x+12.
\]

Since \(a>0\), the left-hand side is positive for \(x\geq0\).
The inequality also implies \(D(x)>0\), because the exponential
factor is positive.

We can therefore divide by \(D(x)\) and take logarithms:

\[
\frac{4x+a}{D(x)}
\leq e^{2G(x+2)}
<
\frac{4x+12}{D(x)}.
\]

Taking logarithms and dividing by two gives

\[
\boxed{
\frac12\ln\left(\frac{4x+a}{D(x)}\right)
\leq G(x+2)
<
\frac12\ln\left(\frac{4x+12}{D(x)}\right).
}
\]

This proves the claimed inequality.

## 5. Sharpness of the constants

### Lower constant

At \(x=0\),

\[
f(0)=a-12.
\]

Therefore the lower auxiliary-function bound is attained at
the endpoint. Equivalently, the lower logarithmic inequality
is an equality at \(x=0\).

The constant \(a\) cannot be increased.

### Upper constant

Since

\[
\lim_{x\to\infty}f(x)=0,
\]

we have

\[
\lim_{x\to\infty}[f(x)+12]=12.
\]

Thus the upper auxiliary expression approaches \(12\).
No smaller upper constant can hold for all \(x\geq0\).

Hence both constants are best possible.

## 6. Numerical verification

The script

`verify_lemma_4_3.py`

uses SciPy, NumPy, mpmath, and Matplotlib.

### High-precision endpoint checks

Precision: 70 decimal digits.

| Quantity | Numerical value |
|---|---:|
| \(G(2)\) | 0.613705638880109381165535757084 |
| \(G(4)\) | 0.28037230554677604783220242375 |
| \(R(0)\) | 3.21651250276201992317585510024 |
| \(R(2)\) | 3.01844785514024489865008243783 |
| \(f(0)\) | -0.19806464762177502452577266241 |
| \(a\) | 11.8019353523782249754742273376 |
| \(a-12\) | -0.19806464762177502452577266241 |

The endpoint identity \(f(0)=a-12\) passed.

The algebraic identity spot-check error was

\[
2.8978173\times10^{-70}.
\]

### Finite-grid checks

The numerical grid contains 6000 equally spaced points
on \([0,50]\).

| Test | Minimum value | Result |
|---|---:|---|
| \(f(x)-(a-12)\) | \(-1.776356839400\times10^{-15}\) | PASS |
| \(-f(x)\) | \(5.758242878073\times10^{-7}\) | PASS |
| Consecutive increments of \(f\) | \(3.638405132733\times10^{-10}\) | PASS |

The tiny negative lower-bound margin is consistent with
floating-point rounding.

### Direct logarithmic checks

| Test | Minimum value | Result |
|---|---:|---|
| \(D(x)\) | \(3.458559777638\) | PASS |
| \(4x+a\) | \(11.80193535238\) | PASS |
| \(4x+12\) | \(12.00000000000\) | PASS |
| Lower logarithmic margin | \(0\) | PASS |
| Upper logarithmic margin | \(1.358084061875\times10^{-9}\) | PASS |

The zero lower margin occurs at \(x=0\), where equality is expected.

## 7. Graph

The graph of the auxiliary function is saved as

`lemma_4_3_auxiliary_function.png`.

It illustrates the numerical behavior of

\[
f(x)=R(x+2)-R(x),
\]

which increases from \(a-12\) towards zero.

The graph is illustrative and does not replace the analytical proof.

## 8. Scope and limitations

The finite-grid tests provide numerical evidence on \([0,50]\).
They do not establish inequalities over the entire half-line.

The global conclusions follow from the analytical properties
of \(R\) established in the paper:

- Convexity of \(R\) on \((-1,\infty)\).
- The limit \(R(x)\to3\).
- The exact endpoint value \(f(0)=a-12\).

The numerical verification independently checks endpoint
identities, the algebraic transformation, and the logarithmic
inequalities at the sampled points.

## 9. Files

- `verify_lemma_4_3.py` — numerical verification script.
- `lemma_4_3_verification_results.txt` — recorded numerical results.
- `lemma_4_3_auxiliary_function.png` — graph of the auxiliary function.
- `README.md` — mathematical proof and verification documentation.

## 10. Conclusion

The numerical checks passed, and the analytical argument
establishes the auxiliary-function inequality and the
logarithmic bounds for every \(x\geq0\).

Both constants

\[
\boxed{
a=\frac{7e^{10/3}-e^4}{12},
\qquad b=12
}
\]

are best possible.
