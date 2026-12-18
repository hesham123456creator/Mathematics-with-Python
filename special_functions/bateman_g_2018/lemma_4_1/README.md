# Lemma 4.1 — Generalized Bateman G-Function

## 1. Reference

Mahmoud et al., “Generalized Bateman's G-function and its bounds”,
Journal of Computational Analysis and Applications, Vol. 24, No. 1 (2018),
pp. 23–40.

Section 4, Lemma 4.1, equation (29).

## 2. Published statement

For \(x>0\) and \(0<h<2\),

\[
\boxed{
G_h(x)<\frac{2}{x}+\frac{h(2-h)}{2x^2}.
}
\]

The generalized Bateman G-function has the integral representation

\[
G_h(x)=2\int_0^\infty
\frac{1-e^{-ht}}{1-e^{-2t}}e^{-xt}\,dt.
\tag{1}
\]

We also use

\[
\frac1x=\int_0^\infty e^{-xt}\,dt,
\qquad
\frac1{x^2}=\int_0^\infty te^{-xt}\,dt.
\tag{2}
\]

## 3. Analytical proof

Define

\[
F_h(x)=G_h(x)-\frac2x-\frac{h(2-h)}{2x^2}.
\]

Using (1) and (2), we obtain

\[
F_h(x)=\int_0^\infty K_h(t)e^{-xt}\,dt,
\]

where

\[
K_h(t)=
2\frac{1-e^{-ht}}{1-e^{-2t}}
-2-\frac{h(2-h)}2t.
\]

For \(t>0\) and \(0<h<2\),

\[
0<1-e^{-ht}<1-e^{-2t}.
\]

Consequently,

\[
0<
2\frac{1-e^{-ht}}{1-e^{-2t}}
<2.
\]

It follows that

\[
K_h(t)<-\frac{h(2-h)}2t<0.
\]

Since \(e^{-xt}>0\) for \(x,t>0\), we conclude that

\[
F_h(x)<0.
\]

Therefore,

\[
\boxed{
G_h(x)<\frac2x+\frac{h(2-h)}{2x^2}.
}
\]

This proves the published Lemma 4.1.

## 4. Stronger derived upper bound

The integral representation (1) also gives a stronger result.

Indeed, for \(t>0\) and \(0<h<2\),

\[
0<
\frac{1-e^{-ht}}{1-e^{-2t}}
<1.
\]

Thus,

\[
0<G_h(x)
<
2\int_0^\infty e^{-xt}\,dt.
\]

Hence,

\[
\boxed{
0<G_h(x)<\frac2x,
\qquad x>0,\quad 0<h<2.
}
\]

This is a stronger upper bound than the one stated in Lemma 4.1.
It follows directly from the integral representation and does not
require the additional \(x^{-2}\) term.

## 5. Numerical verification

Verification script:

`verification/verify_lemma_4_1.py`

Working precision: 80 decimal digits.

Test parameters:

\[
h\in\{0.25,0.5,1,1.5,1.75\}.
\]

The verification used:

- 40 kernel sign tests.
- 45 tests of the published inequality.
- 45 tests of the stronger inequality.

Results:

- All tested kernel values were strictly negative.
- All 45 published inequality tests passed.
- All 45 stronger inequality tests passed.

Maximum published-bound difference:

\[
-0.0025001098418202121173239422418906113.
\]

Minimum sampled kernel value:

\[
-5.000090795737404868789009552465527.
\]

**Numerical verification: PASS**

These numerical tests support the analytical proof; they do not
replace it.

## 6. Graphical illustration

Plotting script:

`plots/plot_lemma_4_1.py`

Generated figure:

`plots/lemma_4_1_bounds.png`

The figure compares \(G_h(x)\), the published upper bound, and the
stronger upper bound \(2/x\), for

\[
h=0.5,\qquad h=1,\qquad h=1.5.
\]

The plots illustrate that \(G_h(x)\) remains below both upper bounds
throughout the displayed range.

## 7. Conclusion

Lemma 4.1 has been analytically proved and numerically tested.

In addition, the integral representation yields the stronger bound

\[
\boxed{
0<G_h(x)<\frac2x,
\qquad x>0,\quad 0<h<2.
}
\]

The published result and the stronger derived result are recorded
separately to preserve the distinction between the source theorem
and our additional observation.
