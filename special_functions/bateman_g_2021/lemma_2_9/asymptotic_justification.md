# Rigorous justification of the asymptotic expansions

The integral representation is

\[
G(x)=\int_0^\infty e^{-xt}K(t)\,dt,
\qquad
K(t)=\frac{2}{1+e^{-t}}.
\]

Differentiation under the integral sign gives

\[
-G'(x)=\int_0^\infty te^{-xt}K(t)\,dt.
\]

The Taylor expansion at the origin is

\[
K(t)=1+\frac t2-\frac{t^3}{24}
+\frac{t^5}{240}-\frac{17t^7}{40320}
+\frac{31t^9}{725760}+O(t^{11}).
\]

The kernel is smooth near zero. Taylor's theorem therefore provides
a bounded remainder of order \(t^{11}\) on a sufficiently small
interval. On the complementary interval, the exponential factor
\(e^{-xt}\) makes the contribution exponentially small as
\(x\to\infty\). Applying Watson's lemma gives

\[
G(x)=\frac1x+\frac1{2x^2}
-\frac1{4x^4}+\frac1{2x^6}
-\frac{17}{8x^8}+\frac{31}{2x^{10}}
+O(x^{-12}).
\]

Applying the same argument to the integral for \(-G'(x)\) gives

\[
G'(x)=-\frac1{x^2}-\frac1{x^3}
+\frac1{x^5}-\frac3{x^7}
+\frac{17}{x^9}-\frac{155}{x^{11}}
+O(x^{-13}).
\]

These expansions are justified independently from the integral
representation; the derivative expansion is not obtained merely
by formally differentiating an unspecified asymptotic remainder.

Substitution into the definitions of \(L,L_1,L_2\), with the
corresponding shifted expansion for \(G(x+1)\), yields

\[
L_2(x)=\frac{84}{x^9}+O(x^{-10}),
\]

\[
L_1(x)=-\frac{21}{4x^8}+O(x^{-9}),
\]

and

\[
L(x)=\frac{3}{4x^7}+O(x^{-9}).
\]

In particular,

\[
\lim_{x\to\infty}L_2(x)
=\lim_{x\to\infty}L_1(x)
=\lim_{x\to\infty}L(x)=0.
\]

These limits are the only asymptotic facts required for the
finite-difference sign-propagation argument.
