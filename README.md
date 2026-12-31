# Quantum Timestamped Entanglement

How many qubits must each node keep to distill a perfect Bell pair from three heralds? Suppose each herald independently supplies a balanced single-excitation link with probability $`q`$, otherwise the vacuum. With an unknown uniform phase common to the triple, the optimal success for $`0\lt q\lt 1`$ is

```math
P_{\mathrm{one}}=\frac{q^2(3-q)}4,\qquad
P_{\mathrm{full}}=\frac{3q^2}4 .
```

At 80% genuine heralds, keeping one qubit per node after the second arrival gives **35.2%** success. Keeping both qubits gives **48%**. Both receivers use all three inputs. The first applies an overlapping measurement on the first two links, announces which subspace survived and keeps a Bell qubit or one input for processing with the third. The [proof](science/memory.md) allows adaptive classical communication and counts all quantum memory between stages. [Broadfoot, Dorner and Jaksch](https://arxiv.org/pdf/0912.3214) supplied the full-storage construction.

With **four or five heralds** under that same static phase, the full-storage optima climb to **69.12%** and **77.44%**. [Pairing without revealing orientations](science/hidden-positions.md) works even when the nodes have no record of which heralds were genuine. Bob announces pairs of positions containing one of his excitations each. Alice finds a pair that also contains one of hers. The two possible assignments remain coherent. For $`n\to\infty`$ with $`nq^2\to0`$, testing consecutive dyads with just one qubit retained per node already attains the leading perfect success $`nq^2/4`$.

With **phase drift**, the target changes. In a worked example at the same genuine probability, the [overlapping filter](science/robustness.md#using-all-three-pairs) succeeds on 48% of triples with Bell fidelity at least $`F_*=(1+e^{-0.1})/2`$, about 95.24%. The [closest-pair fallback](science/receiver.md) gives 44.8%. Any receiver using only a timestamp-selected pair succeeds on at most 33.641% at that target. The optimal one-qubit probability with drift remains open.

| Question | Result and scope |
| --- | --- |
| How much does a second stored qubit buy? | [Exact probabilities and matching receivers](science/memory.md) |
| How often can an unlabelled block yield a Bell pair? | [Optimal sectors, the fidelity tradeoff through five heralds and rare genuine links](science/hidden-positions.md) |
| What do three heralds buy? | [Finite receiver and matched two-input bound](science/receiver.md) |
| How much does noise erode the gain? | [Storage, latency and both false-herald products](science/robustness.md) |
| What is the best rate in a sparse stream? | [Optimal Poisson-stream rate](science/stream.md) |
| Can three heralds reveal the long-stream loss? | [Matched phase clocks and the four-herald test](science/matched-phase-diagnostics.md) |
| How do I reproduce the examples? | [Verification commands and expected outputs](verification/README.md) |

## From one triple to a stream

Each isolated herald is separable after averaging over the unknown optical phase. The usable entanglement comes from the phase correlation between arrivals. For an ideal stream with **one false-herald product state**, Poisson herald rate $`\lambda`$, wrapped Brownian phase diffusion rate $`D`$, and fixed genuine probability $`q`$, the optimal sparse distillable rate is

```math
R=C q^2\frac{\lambda^2}{D}+o\!\left(\frac{\lambda^2}{D}\right),
\qquad C=\frac{\ln 2-\pi^2/24}{2\ln 2}\approx0.20336 .
```

The long observation limit precedes the sparse limit. Pair processing reaches the leading term. On clean streams, three-herald processing also reaches the next coefficient. The streaming protocol uses block hashing after the bounded-memory front end. The finite receiver delivers its heralded Bell pair directly.

## What three heralds cannot identify

At any three supplied timestamps, two phase clocks can give exactly the same source state. A fourth herald exposes their second-harmonic difference using local measurements. Yet at fixed Poisson herald rate $`\lambda`$, with ideal memories and all heralds genuine, the long-stream deficits from $`\lambda`$ ebits per unit time are $`\Theta(\sqrt{\lambda\kappa})`$ for Brownian drift and $`(\kappa/4)\log_2(\lambda/\kappa)+O_\lambda(\kappa)`$ for rare $`\pi`$ phase jumps with residual diffusion. Here the long observation limit precedes $`\kappa\downarrow0`$.

The [matched-clock result](science/matched-phase-diagnostics.md) uses the same harmonic construction as [Quantum Phase Drift Capacity](https://github.com/GoGoKo699/Quantum-Phase-Drift-Capacity), which studies unassisted transmission at fixed cadence.

## When one herald is much more reliable

An adaptive pairing of five labels can deliver a perfect Bell pair on four chances in fourteen in the one-excitation-per-node sector. The best fixed pairing gives three. [Proof and example](science/unequal-heralds.md)

## Read the science

Start with the [source and timing model](science/model.md), or follow the [scientific account](science/README.md). The [related work](references/RELATED_WORK.md) covers prior two-copy and three-to-one distillation, flexible pairing and the stochastic rate question. [Download the BibTeX bibliography](references/references.bib).

## Study the result

The [30 milestones](learning/MILESTONES.md) follow a worked triple and a four-position pairing through memory limits, stream distillation and phase diagnosis. The [Preskill bridge](learning/ANCHOR_BRIDGE.md) connects the argument to *Quantum Shannon Theory*, updated June 2025.

## What is a timestamp worth in a sparse stream?

For genuine links with arrival order but no timing information, sparse Brownian phase diffusion reduces the optimal yield to λ³/(4D² ln 2) to leading order, a further factor of order λ/D below timestamped reception.

[Proof and scope](science/hidden-gaps.md) · [Reproduce the calculation](verification/README.md#hidden-gaps)

## Purpose

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
