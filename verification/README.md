# Reproduce the numerical checks

Run from the repository root with Python 3.10 or later. The memory and hidden-position checks use only the standard library. Install NumPy for the other two scripts and SciPy for the matched-clock check.

```sh
python3 verification/check_memory.py
python3 verification/check_hidden_positions.py
python3 verification/check.py
python3 verification/check_matched_phase.py
```

## Memory between arrivals

The [memory check](check_memory.py) expands the computational basis of all 27 genuine and false-label strings. It sums amplitudes within each charge and measurement record before computing squared norms and Bell overlaps. The two receiver implementations use the raw bits, including the bits lost when a link is discarded. The test never supplies the genuine labels to the receiver.

At $`q=4/5`$ the [two optima](../science/memory.md) give $`12/25`$ with full storage and $`44/125`$ with one qubit retained per node. The check separates the unnormalized three-genuine sector norms. They are $`(3,3)`$ with both qubits and $`(3,1)`$ for the sequential strategy. It also checks 12 input settings with variable excitation probability and tests that reversing the announcing node can lose success.

Three controls expose different failures. Omitting the filter scaling doubles the weight of each hypothetical diagonal input. Removing the memory restriction permits six units of three-genuine weight instead of four. A phase slip of $`\pi`$ on the middle link leaves acceptance $`12/25`$ but lowers the unnormalized Bell overlap to $`4/25`$. The noisy calculation enumerates all 64 quarter-turn phase triples at two sets of label probabilities and reproduces the [clock bounds](../science/robustness.md#using-all-three-pairs). The analytical proof supplies the upper bounds over arbitrary operations.

## Hidden positions

The [pattern check](check_hidden_positions.py) generates matchings independently of Bob's support, then counts compatible outcomes for each string. Through eight heralds it tests 1,277 genuine-set and count cases after ordering the parties by count. It groups amplitudes by every surviving classical and discarded-bit record. Each accepted record has both complementary orientations with equal amplitude. Through five heralds a control that leaks Bob's support keeps the same acceptance but cuts accepted Bell fidelity to one half wherever acceptance is positive.

With balanced links and $`q=4/5`$, four and five heralds give perfect success $`432/625`$ and $`484/625`$. At average accepted fidelity $`19/20`$ the [frontier](../science/hidden-positions.md#exact-sectors) gives acceptance $`96/125`$ and $`968/1125`$. The check also exercises unequal amplitudes, compares total-occupation blocks against genuine-set vectors through size six and integrates the one-link product comparison with quarter turns. Enumeration verifies the receiver and finite identities. The [proof](../science/hidden-positions.md) supplies the general upper bounds and the dilute asymptotic.

## Drift and sparse streams

The [finite and sparse check](check.py) constructs the two- and three-herald density matrices in the original physical basis by summing over the genuine and false clicks and averaging the Brownian phases. It checks the branch weights and Bell fidelities after excitation-count projection and filtering, including the dephased three-link example with both false-click products. The two-herald negativity comes from diagonalizing the partial transpose. Checks also cover the sign change under two types of false clicks and the equality between the connected three-herald yield and the conditional mutual information of the clean block.

The sparse-rate checks use Gauss–Legendre quadrature in a squared gap coordinate. For the one-dimensional integral the numerical estimate agrees with the analytical coefficient. For the connected three-herald integral and gap moment the script checks agreement between truncating dimensionless gaps at 14 and 24. This is a numerical consistency check on the coefficients and does not bound the quadrature tails or replace the analytical derivations.

## Matched clocks

The [matched-clock script](check_matched_phase.py) checks equality of the complete clean source states up to three heralds, the four-herald coherence that gives the exact discrimination probability, and the jump-parity entropy integral. See the [proof](../science/matched-phase-diagnostics.md) for the long-record rate bounds.

## Hidden gaps

[Proof](../science/hidden-gaps.md) · [Script](check_hidden_gaps.py)

Builds the entire averaged auxiliary matrix through five arrivals. Its eigenvalue entropy tests the coefficient before taking the long-stream limit.

Run with Python 3.11 or later with NumPy at the repository root, keeping assertions enabled.

```bash
python3 verification/check_hidden_gaps.py
```

Expected output follows.

```text
2 0.360313
3 0.720627
4 1.08094
5 1.441254
```
