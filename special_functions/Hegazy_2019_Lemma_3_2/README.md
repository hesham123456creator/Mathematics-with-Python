# Hegazy (2019), Lemmas 3.2 and 3.3

This folder records the analytical proofs, symbolic and numerical
verification, and kernel visualizations for Lemma 3.2, together with
the direct deduction and numerical verification of Lemma 3.3.

## Lemma 3.2 — Part 1
- `lemma_3_2_part_1.md`: analytical proof.
- `verify_lemma_3_2_part_1.py`: exact symbolic reductions and rational
  interval certificate.
- `verification_results.txt`: verification output.
- `lemma_3_2_part1_kernel.png`: numerical kernel visualization.

## Lemma 3.2 — Part 2
- `lemma_3_2_part_2.md`: analytical proof.
- `verify_lemma_3_2_part_2.py`: numerical coefficient checks supplementing
  the binomial proof.
- `lemma_3_2_part2_kernel.png`: numerical kernel visualization.
- `lemma_3_2_part_2_verification_results.txt`: verification record.

## Lemma 3.2 — Part 3
- `lemma_3_2_part_3.md`: derivation of the Laplace kernel and analytical
  coefficient-sign argument.
- `verify_lemma_3_2_part_3.py`: exact symbolic identity checks, Taylor
  expansion, coefficient-sign checks, and numerical plotting.
- `lemma_3_2_part_3_verification_results.txt`: verification record.
- `lemma_3_2_part3_kernel.png`: numerical kernel visualization.

The analytical coefficient argument establishes
`C_3(k) < 0` for every integer `k >= 3`, and consequently
`nu_3(t) < 0` for every `t > 0`. See the Part 3 proof document for
the integral-representation justification and the implications for
complete monotonicity.

## Lemma 3.3
- `lemma_3_3.md`: statement and direct deduction from Lemma 3.2.
- `verify_lemma_3_3.py`: high-precision numerical verification.
- `lemma_3_3_verification_results.txt`: numerical verification record.
- `lemma_3_3_verification.png`: three-panel visualization of the
  inequality gaps.

Lemma 3.3 follows directly from the positivity statements for
`L_1`, `L_2`, and `L_3` in Lemma 3.2, with the domains preserved.

## Running the verification scripts

Use Python 3 with the required packages installed:
- SymPy for symbolic verification.
- mpmath for high-precision evaluation.
- NumPy and Matplotlib for numerical sampling and plots.

Numerical checks and plots are supporting evidence; they do not
replace analytical proofs.
