# Lemma 2.2 — Generalized Bateman G-function

## Source

Mahmoud, M. and Almuashi, H. (2018).
"Generalized Bateman's G-function and its bounds."
Journal of Computational Analysis and Applications,
Vol. 24, No. 1, pp. 23–40.

Section 2, Lemma 2.2, equation (17).

## 1. Definition

For x > 0 and 0 < h < 2,

G_h(x) = psi((x+h)/2) - psi(x/2),

where psi is the digamma function.

## 2. Published identity

For x > 0 and m in N,

G_h(mx) = (1/m) sum_{r=0}^{m-1}
G_{h/m}(x + 2r/m).

## 3. Analytical proof

Using the integral representation,

G_h(x) = 2 integral_0^infinity
[(1-exp(-ht))/(1-exp(-2t))] exp(-xt) dt,

we obtain

sum_{r=0}^{m-1} G_{h/m}(x+2r/m)

= 2 integral_0^infinity
[(1-exp(-ht/m))/(1-exp(-2t))]
exp(-xt)
sum_{r=0}^{m-1} exp(-2rt/m) dt.

The finite geometric sum is

sum_{r=0}^{m-1} exp(-2rt/m)
= (1-exp(-2t))/(1-exp(-2t/m)).

Therefore,

sum_{r=0}^{m-1} G_{h/m}(x+2r/m)

= 2 integral_0^infinity
[(1-exp(-ht/m))/(1-exp(-2t/m))]
exp(-xt) dt.

With t = mu, this becomes

= 2m integral_0^infinity
[(1-exp(-hu))/(1-exp(-2u))]
exp(-mxu) du

= m G_h(mx).

Dividing by m proves the identity.

## 4. Numerical verification

Implementation: Python with mpmath.
Working precision: 50 decimal digits.

| h | x | m | Absolute error |
|---|---|---|---|
| 0.5 | 0.7 | 2 | 0 |
| 1.0 | 1.3 | 3 | 6.6819118e-52 |
| 1.5 | 2.0 | 4 | 0 |
| 1.9 | 0.25 | 5 | 0 |

Numerical verification: PASS.

These tests provide numerical confirmation, not a substitute
for the analytical proof.

## 5. Consequence: ordinary Bateman G-function

Setting h = 1 gives G_1(x) = G(x), and hence

G(mx) = (1/m) sum_{r=0}^{m-1} G(x+2r/m).

This is Corollary 2.3, equation (18), in the paper.

## 6. Status

- Published identity transcribed.
- Analytical proof independently checked.
- Four high-precision numerical tests passed.
- Python verification script saved.
- Graphical visualization: pending.

## 7. Graphical visualization

File:
plots/lemma_2_2_verification.png

Parameters:
h = 1, m = 3, 0.2 <= x <= 5.

The upper panel compares both sides of the identity.
The curves overlap throughout the plotted interval.

The lower panel displays the absolute numerical difference.
The observed differences are consistent with 50-digit
arithmetic precision.

The graph is illustrative numerical evidence and does not
replace the analytical proof.
