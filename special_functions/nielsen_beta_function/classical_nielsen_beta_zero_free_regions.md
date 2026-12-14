# Classical Nielsen Beta Function: Initial Zero-Free Regions

## Research status

**Project:** Research II — Zero-free regions and further strips
**Status:** Two zero-free results proved analytically; further extension remains open.
**Function:**
\[
\beta(s)=\frac12\left[
\psi\left(\frac{s+1}{2}\right)-\psi\left(\frac{s}{2}\right)
\right].
\]

The function is meromorphic, with possible poles at \(s=0,-1,-2,\ldots\). The results below concern points where it is holomorphic.

---

## 1. Integral representation in the right half-plane

For \(\Re(s)>0\),
\[
\beta(s)=\int_0^1\frac{x^{s-1}}{1+x}\,dx
=\int_0^\infty\frac{e^{-st}}{1+e^{-t}}\,dt.
\tag{1.1}
\]

Set
\[
f(t)=\frac{1}{1+e^{-t}},
\qquad
f'(t)=\frac{e^{-t}}{(1+e^{-t})^2}>0.
\]
Since \(f(0)=1/2\) and \(f(t)\to1\) as \(t\to\infty\), integration by parts gives
\[
s\beta(s)=\frac12+\int_0^\infty e^{-st}f'(t)\,dt.
\tag{1.2}
\]

For \(\sigma=\Re(s)>0\),
\[
\begin{aligned}
\left|\int_0^\infty e^{-st}f'(t)\,dt\right|
&\leq \int_0^\infty e^{-\sigma t}f'(t)\,dt\\
&<\int_0^\infty f'(t)\,dt\\
&=f(\infty)-f(0)=\frac12.
\end{aligned}
\]
The inequality is strict because \(\sigma>0\) and \(f'(t)>0\) for all \(t\geq0\). Hence
\[
\boxed{\left|s\beta(s)-\frac12\right|<\frac12
\qquad(\Re(s)>0).}
\tag{1.3}
\]

In particular, \(s\beta(s)\) lies in the open disk with centre \(1/2\) and radius \(1/2\), and therefore
\[
\Re(s\beta(s))>0.
\tag{1.4}
\]

### Theorem 1 — Zero-free right half-plane

\[
\boxed{\beta(s)\ne0\qquad\text{for }\Re(s)>0.}
\]

**Proof.** If \(\beta(s)=0\), then (1.3) would give \(1/2<1/2\), a contradiction. \(\square\)

---

## 2. Extension to the strip \(-1<\Re(s)<0\)

The functional equation
\[
\boxed{\beta(s+1)+\beta(s)=\frac1s}
\tag{2.1}
\]
holds by meromorphic continuation wherever both sides are defined.

### Theorem 2 — Zero-free adjacent strip

\[
\boxed{\beta(s)\ne0\qquad(-1<\Re(s)<0).}
\]

**Proof.** Suppose that \(\beta(s)=0\) for \(-1<\Re(s)<0\). The recurrence (2.1) gives
\[
\beta(s+1)=\frac1s,
\qquad
(s+1)\beta(s+1)=1+\frac1s.
\tag{2.2}
\]
Since \(\Re(s+1)>0\), estimate (1.3), applied to \(s+1\), implies
\[
\left|(s+1)\beta(s+1)-\frac12\right|<\frac12.
\]
Using (2.2), this becomes
\[
\left|\frac12+\frac1s\right|<\frac12.
\tag{2.3}
\]
But
\[
\left|\frac12+\frac1s\right|
=\frac{|s+2|}{2|s|}>\frac12,
\]
because
\[
|s+2|^2-|s|^2=4(\Re(s)+1)>0.
\]
This contradicts (2.3). \(\square\)

---

## 3. Combined zero-free conclusion

Theorems 1 and 2 establish
\[
\boxed{\beta(s)\ne0\qquad\text{throughout }\Re(s)>-1,}
\]
at all points in this region where \(\beta\) is defined. In particular, the pole at \(s=0\) is not a zero.

Separately, the completed and computationally certified digamma-difference manuscript establishes exactly two simple zeros in
\[
-2<\Re(s)<-1,
\]
at approximately
\[
s_\pm=-1.3465164914758603341
\pm1.0551600642781702897\,i.
\]
Since \(D(s)=2s\beta(s)\) and \(s\ne0\) in this strip, these are also exactly the two simple zeros of the classical Nielsen beta function there.

Thus the current certified/proved picture is:

- \(\Re(s)>-1\): zero-free, by Theorems 1 and 2 above.
- \(-2<\Re(s)<-1\): exactly two simple zeros, by the separate certified manuscript.

---

## 4. Scope and next question

The arguments above do **not** establish zero-freeness in the remaining left half-plane, nor do they classify all zeros outside the first certified strip.

**Next research question:** Can the recurrence relation, together with the disk estimate (1.3), yield further zero-free regions to the left of \(\Re(s)=-1\), for example in \(-3<\Re(s)<-2\)?

This question remains open in the present research notes. No claim is made here about a global classification of the zeros.

---

## 5. Reproducibility and literature note

The integral representation and recurrence used here are standard representations/properties of the classical Nielsen beta function. See, for example:

1. “An Approximation Formula for Nielsen’s Beta Function Involving the Trigamma Function,” *Mathematics* (2022), which records the digamma definition, integral representation, and recurrence.
2. K. Nantomah, “Some Analytical Properties of the Nielsen’s Beta Function,” *Gulf Journal of Mathematics* (2025), which records equivalent integral, series, and digamma representations and the recurrence.

The zero-free theorems and their proofs in Sections 1–3 are the deductions developed in this research note. The cited literature is included for the standard identities, not as attribution of these particular zero-free conclusions.

**Research discipline:** Keep proved theorems, numerical observations, conjectures, and open questions distinct. Complete and check each proof before moving to the next region.
