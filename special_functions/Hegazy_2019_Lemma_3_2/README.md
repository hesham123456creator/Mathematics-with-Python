# Hegazy (2019), Lemma 3.2

This folder records the analytical proofs, symbolic and numerical
verification, and kernel visualizations for the three parts of
Lemma 3.2.

## Part 1
- `lemma_3_2_part_1.md`: analytical proof.
- `verify_lemma_3_2_part_1.py`: exact symbolic reductions and rational
  interval certificate.
- `verification_results.txt`: verification output.
- `lemma_3_2_part1_kernel.png`: numerical kernel visualization.

## Part 2
- `lemma_3_2_part_2.md`: analytical proof.
- `verify_lemma_3_2_part_2.py`: numerical coefficient checks supplementing
  the binomial proof.
- `lemma_3_2_part2_kernel.png`: numerical kernel visualization.
- `lemma_3_2_part_2_verification_results.txt`: verification record.

## Part 3
- `lemma_3_2_part_3.md`: derivation of the Laplace kernel and analytical
  proof that its coefficient sequence is strictly negative.
- `verify_lemma_3_2_part_3.py`: exact symbolic identity checks, Taylor
  expansion, coefficient-sign checks, and numerical plotting.
- `lemma_3_2_part_3_verification_results.txt`: verification record.
- `lemma_3_2_part3_kernel.png`: numerical kernel visualization.

The analytical argument establishes that
`C_3(k) < 0` for every integer `k >= 3`, and hence that
`nu_3(t) < 0` for every `t > 0`.

The remaining work for Part 3 is to present the integral-representation
justification carefully and complete the implications for complete
monotonicity. The numerical graph is supporting evidence, not a
replacement for the analytical proof.

## Running the verification scripts

Use Python 3 with SymPy installed for the symbolic verification.
The numerical plotting script also requires NumPy and Matplotlib.
Plots are illustrative and do not replace analytical proofs.
