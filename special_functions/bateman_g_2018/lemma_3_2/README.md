# Lemma 3.2 — Complete Monotonicity of Generalized Bateman's G-Function

## 1. Objective

We investigate the complete monotonicity assertions in Lemma 3.2 for

\[
G_h(x)=\psi\left(\frac{x+h}{2}\right)-\psi\left(\frac{x}{2}\right),
\]

where \(0<h<2\) and \(x>0\).

The functions are

\[
\chi_{s,1}(x,h)=G_h(x)-\frac{s}{x},
\qquad s\leq h,
\]

and

\[
\chi_{s,r}(x,h)=G_h(x)-\frac{s}{x^r},
\qquad s<0,\quad r=2,3,\ldots.
\]

Our objective is to establish strict complete monotonicity.

## 2. Laplace Integral Representation

We use

\[
G_h(x)=
2\int_0^\infty
\frac{1-e^{-ht}}{1-e^{-2t}}e^{-xt}\,dt
\]

and

\[
\frac{1}{x^r}
=
\int_0^\infty
\frac{t^{r-1}}{(r-1)!}e^{-xt}\,dt.
\]

Therefore,

\[
\chi_{s,r}(x,h)
=
\int_0^\infty K_{h,s,r}(t)e^{-xt}\,dt,
\]

where

\[
K_{h,s,r}(t)=
2\frac{1-e^{-ht}}{1-e^{-2t}}
-\frac{s\,t^{r-1}}{(r-1)!}.
\]

## 3. Fundamental Kernel Inequality

We prove

\[
2\frac{1-e^{-ht}}{1-e^{-2t}}>h,
\qquad t>0,\quad 0<h<2.
\]

Define

\[
g(h,t)=
2(1-e^{-ht})-h(1-e^{-2t}).
\]

For fixed \(t>0\),

\[
g(0,t)=0,\qquad g(2,t)=0,
\]

and

\[
\frac{\partial^2g}{\partial h^2}
=-2t^2e^{-ht}<0.
\]

Thus \(g\) is strictly concave in \(h\). It lies strictly above the chord joining its endpoint values. Hence

\[
g(h,t)>0,\qquad 0<h<2.
\]

Since \(1-e^{-2t}>0\), we obtain

\[
\boxed{
2\frac{1-e^{-ht}}{1-e^{-2t}}>h.
}
\]

## 4. Proof of Strict Complete Monotonicity

### Case 1: \(r=1,\ s\leq h\)

The kernel is

\[
K_{h,s,1}(t)=
2\frac{1-e^{-ht}}{1-e^{-2t}}-s.
\]

The fundamental inequality gives

\[
K_{h,s,1}(t)>h-s\geq0.
\]

Therefore,

\[
K_{h,s,1}(t)>0.
\]

### Case 2: \(r\geq2,\ s<0\)

We have

\[
K_{h,s,r}(t)=
2\frac{1-e^{-ht}}{1-e^{-2t}}
+\frac{|s|t^{r-1}}{(r-1)!}>0.
\]

Thus the kernel is strictly positive in both cases.

### Differentiation under the integral

For fixed \(x>0\), the kernel is bounded near zero and has at most polynomial growth at infinity. The exponential factor ensures integrability, locally uniformly for \(x>0\).

Differentiation under the integral sign gives

\[
(-1)^n\chi_{s,r}^{(n)}(x,h)
=
\int_0^\infty
K_{h,s,r}(t)t^ne^{-xt}\,dt>0.
\]

Consequently,

\[
\boxed{
(-1)^n\chi_{s,r}^{(n)}(x,h)>0,
\qquad n=0,1,2,\ldots.
}
\]

Both functions are strictly completely monotonic under their respective parameter conditions.

## 5. Symbolic Verification

Verification script:

`verification/verify_lemma_3_2.py`

The script checks:

- \(g(0,t)=0\).
- \(g(2,t)=0\).
- \(g_{hh}(h,t)=-2t^2e^{-ht}\).
- The identity

\[
K(h,t)-h=
\frac{g(h,t)}{1-e^{-2t}}.
\]

All symbolic checks passed.

## 6. Numerical Verification

The verification script uses 80 decimal digits of precision.

| Test | Number of tests | Result |
|---|---:|---|
| Fundamental kernel inequality | 42 | PASS |
| \(r=1,\ s\leq h\) | 168 | PASS |
| \(r\geq2,\ s<0\) | 630 | PASS |
| **Total** | **840** | **PASS** |

The numerical tests support the analytical argument but do not replace the proof.

## 7. Project Structure

```text
lemma_3_2/
├── README.md
└── verification/
    └── verify_lemma_3_2.py
```

## 8. Conclusion

The Laplace kernel is strictly positive in both parameter regimes. Its Laplace transform is therefore strictly completely monotonic.

The analytical proof and the symbolic and numerical verification are consistent.

**Verification note:** Numerical tests cover selected parameter values. The general conclusion follows from the analytical kernel argument, not from numerical testing.

## 9. Graphical Illustration of Kernel Positivity

The following figure illustrates the positivity of the Laplace kernels
for two representative parameter choices.

![Lemma 3.2 kernel positivity](plots/lemma_3_2_kernel_positivity.png)

### Case 1: Boundary case

Parameters:
\[
h=1,\qquad s=1,\qquad r=1.
\]

The plotted kernel is strictly positive for \(t>0\), although it approaches
zero as \(t\to0^+\).

Minimum on the numerical plotting grid:

\[
4.999999999810711\times10^{-6}.
\]

### Case 2: Higher-order case

Parameters:
\[
h=1,\qquad s=-1,\qquad r=2.
\]

The plotted kernel is strictly positive for \(t>0\).

Minimum on the numerical plotting grid:

\[
1.0000149999999999.
\]

The numerical graph supports the analytical positivity proof.
It is illustrative and does not replace the proof for all \(t>0\).
