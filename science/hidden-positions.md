# Pairing heralds without revealing their orientations

[Source model](model.md) · [Three-herald memory comparison](memory.md) · [Checks](../verification/README.md#hidden-positions)

Four heralds contain three genuine links and a vacuum at an unknown position. Alice sees one excitation and Bob sees two. **They can always recover a perfect Bell pair.** Bob announces a partition into two pairs, each containing one of his excitations. Alice identifies the pair containing hers. The two nodes now know that both links in that pair are genuine, while neither knows which end holds which excitation. The two possible orientations still interfere.

This example extends to blocks of arbitrary size. It gives the exact success probability through five heralds and explains why one qubit of memory per node can recover the leading success probability when genuine links are sufficiently rare.

## Model and results

Use $`n\ge2`$ offered heralds, one unknown uniform phase $`\phi`$ common to the block, ideal storage and local operations with classical communication (LOCC). Each label independently supplies vacuum $`|00\rangle`$ with probability $`w=1-q`$ or the following state with probability $`q`$.

```math
|\psi_\phi\rangle
=\sqrt{1-p}\,|01\rangle+e^{i\phi}\sqrt p\,|10\rangle .
```

Take $`0\lt p\lt1`$ and $`0\lt q\lt1`$. Write $`u=qp`$ and $`v=q(1-p)`$ for the probabilities of an excitation at Alice and Bob, respectively. The nodes have no phase record, genuine labels or initial shared entanglement. The full receiver may store all raw qubits and use arbitrary local workspace. It delivers at most one standard Bell pair per block. Success is measured per offered block, including rejections.

Let $`S_n`$ be optimal perfect success. For balanced amplitudes $`p=1/2`$,

```math
\begin{aligned}
 S_4 &= q^2w^2+3q^3w+\tfrac{7}{8} q^4,\\
 S_5 &= \tfrac{5}{4} q^2w^3+5q^3w^2
       +\tfrac{35}{8}q^4w+\tfrac{15}{16}q^5.
\end{aligned}
```

At $`q=0.8`$ these are **69.12%** and **77.44%**. Testing fixed disjoint pairs gives 53.76% for either block size. The [sector formula](#exact-sectors) also handles unequal amplitudes. For $`n\to\infty`$ with $`nq^2\to0`$, a [one-qubit sequential receiver](#rare-genuine-links) achieves the full optimum to leading order, $`S_n\sim n u v`$. This limit concerns success per block under a static phase. The [sparse Poisson rate](stream.md) concerns ebits per time under phase diffusion.

## What the counts reveal

Let $`A,B`$ denote the sets of positions occupied at Alice and Bob. They are disjoint and their union is the hidden genuine set $`G`$. Write $`a,b`$ for their sizes. At fixed $`G`$, the amplitude of each assignment has the same phase $`e^{ia\phi}`$ within a count sector. Averaging over $`\phi`$ removes coherence between different counts. The source already mixes different genuine sets classically. Reading the two counts locally therefore preserves the entire averaged density matrix.

Given the counts, $`G`$ is uniform over the $`(a+b)`$-subsets. Its normalized vector is

```math
|T_{G,a}\rangle =
\binom{a+b}{a}^{-1/2}
\sum_{A\subseteq G,\ \lvert A\rvert=a}
 |A\rangle |G\setminus A\rangle .
```

The sector state $`\rho_{ab}`$ is the uniform mixture of these vectors' projectors. Its probability in the original party order is

```math
\Pr(a,b)=\binom{n}{b}\binom{n-b}{a}
        u^a v^b w^{n-a-b}.
```

For the conditional protocol and bounds, relabel the parties so that $`a\le b`$. If either count is zero, every component is a product and perfect success is zero. Below assume $`a\ge1`$.

## Announce a pattern

Set $`m=\min(b,n-b)`$. Bob's outcomes are patterns of $`m`$ unordered disjoint pairs. An outcome is compatible with a local string if each pair contains exactly one of Bob's excitations. The unpaired positions are then all empty at Bob when $`b\le n/2`$ and all occupied there when $`b\gt n/2`$.

For each pattern $`h`$ let $`\Pi_h`$ project onto all compatible strings in Bob's count sector. Bob uses one Kraus operator per outcome,

```math
K_h=\Pi_h/\sqrt L,\qquad
L=\binom{b}{m}\binom{n-b}{m}m! .
```

Indeed each string participates in $`L`$ patterns. Choose the occupied and empty positions to pair and then a bijection between the choices. The diagonal effects thus sum to the identity on the sector. A local implementation coherently attaches the uniform superposition of compatible pattern labels to each string and measures only that register. The strings are retained, so this is an isometry. Uncomputing any auxiliary workspace used to generate the labels prevents it from retaining an orientation record.

Bob sends $`h`$ to Alice. She measures her count in each announced pair. If none contains an excitation she rejects. Otherwise she announces the first occupied pair in a fixed ordering. Both nodes may read every other position in the computational basis. On the selected pair the two assignments are interchanged by swapping the occupied and empty positions on both sides. This swap preserves $`G`$, both counts, the pattern, Alice's selection and every other recorded bit. The two assignments have equal amplitudes and there are no other alternatives. Each node maps its two possible local positions to a logical qubit, with opposite conventions, to obtain $`|\Phi^+\rangle`$. Every accepted record gives the same target. Recording which positions Bob occupies before the announcement would leave a mixture of products.

The probability calculation uses just the diagonal because all the selection effects are diagonal. Conditional on a fixed Bob string and compatible pattern, Alice's $`a`$ excitations are uniform among his $`n-b`$ empty positions. Exactly $`m`$ of those are paired. Hence the probability of a perfect pair is

```math
L_{ab}=1-\frac{\binom{n-b-m}{a}}{\binom{n-b}{a}} .
```

Use a zero numerator if fewer than $`a`$ places remain. The protocol uses count messages, Bob's pattern and Alice's selected pair or rejection. A direct description of the pattern takes at most $`2m\lceil\log_2 n\rceil`$ bits. There is no gate or latency bound in this full-storage comparison.

## A separable comparison

Let $`\Lambda`$ be the success operation including corrections, $`\Phi=|\Phi^+\rangle\langle\Phi^+|`$ and $`T`$ any positive input. Write $`P`$ for the trace of the accepted output and $`J`$ for its unnormalized Bell overlap. Consider the linear score

```math
E(T)=\mathrm{Tr}\big[(2\Phi-I)\Lambda(T)\big]=2J-P .
```

A product state has Bell overlap at most half its trace by Cauchy–Schwarz. Thus $`E(T)\le0`$ for separable inputs because every LOCC success operation preserves separability. The eigenvalues of $`2\Phi-I`$ are $`\pm1`$, and trace cannot increase on acceptance. It follows that $`E(H)\ge-\mathrm{Tr}(H)`$ for any positive $`H`$. Whenever $`T+H`$ is separable,

```math
E(T)\le -E(H)\le\mathrm{Tr}(H).
```

For perfect delivery $`E(T)=P`$. Any less faithful outputs counted as successes lower the score relative to the acceptance probability.

To bound a count sector, start from a product of uniform superpositions of all local subsets of sizes $`a,b`$, now allowing overlaps. At position $`j`$ give the occupied level at **both** nodes the same random phase $`\theta_j`$, independent and uniform across positions. This mixture of product states is separable. Averaging removes a matrix entry exactly when the total occupation vectors differ. At position $`j`$ that total is zero, one or two.

A pair of disjoint subsets has no position with total two. Its entire vector of totals specifies precisely $`G`$. Thus the block with disjoint subsets is the same equal-amplitude mixture $`\rho_{ab}`$ as above, times its probability

```math
p_0=\frac{\binom{n-b}{a}}{\binom{n}{a}} .
```

There is no coherence to the remaining positive block of trace $`1-p_0`$. Divide the comparison state by $`p_0`$ to obtain $`\rho_{ab}+H`$. This is a mathematical comparison only. The nodes never need an operation testing disjointness. Independent phases at the two ends of the same position would erase the desired off-diagonal entries.

## Exact sectors

Let $`R_{ab}`$ be the supremum of the score on a normalized sector. For a zero count it is zero, attainable by rejecting everything. The pairing protocol and the separable comparison give

```math
L_{ab}\le R_{ab}\le
\min\left(1,\frac{1-p_0}{p_0}\right).
```

For $`a=1`$, the upper bound equals $`\min(1,b/(n-b))`$, exactly $`m/(n-b)`$ from the receiver. For any $`a\ge1`$ with $`a+2b\gt n`$, the receiver always succeeds. In particular, if $`b\gt n/2`$, every empty position at Bob belongs to a pair. These cases and the zero-count products cover all sectors for $`n\le5`$. The first undecided case here is $`n=6`$, $`a=b=2`$, where the receiver gives $`5/6`$ and the upper bound is one.

For any fixed success operation, linearity gives the overall score as the sum of the sector scores weighted by their original count probabilities. This bounds even a receiver that never measures the counts. In every solved sector perfect success attains the score. For balanced amplitudes, averaging over Alice's binomial count given the number of genuine links gives the following conditional perfect successes.

| Offered block | Two genuine | Three genuine | Four genuine | Five genuine |
| --- | ---: | ---: | ---: | ---: |
| Four | 1/6 | 3/4 | 7/8 | — |
| Five | 1/8 | 1/2 | 7/8 | 15/16 |

Fewer than two genuine links give zero. Multiplying each column by the corresponding binomial probability for the genuine count gives the displayed $`S_4,S_5`$. With four offered and three genuine, the mixed local counts always work. [Broadfoot, Dorner and Jaksch, Eq. (16)](https://arxiv.org/pdf/0912.3214) give a distillable-subspace construction whose multiplicity factor here is $`(\binom{3}{a}-1)/(\binom{4}{a}-1)`$, equal to $`2/3`$ or $`2/5`$ for announcing count one or two. The pattern measurement keeps both orientations available across multiple candidate pairs.

For $`n\le5`$ and required **average accepted fidelity** $`1/2\lt F\le1`$, the optimal acceptance probability is

```math
P_{\max}(F)=\min\left(1,\frac{S_n}{2F-1}\right).
```

Indeed $`(2F-1)P\le 2J-P\le S_n`$. Accept enough failures with output $`|00\rangle`$ to reach the bound. Each such output has fidelity $`1/2`$ and contributes zero to the score. This last step uses an average over accepted records. A fidelity floor for each public record is a separate requirement.

## Rare genuine links

There is a second separable comparison that covers an arbitrary block without resolving its counts. At fixed $`\phi`$ let $`\rho_\phi`$ be the one-herald mixture. Set $`x=uv/w`$. Average the outer product of the following unnormalized product vector with itself over a uniform auxiliary phase $`\theta`$.

```math
\begin{aligned}
&\left(\sqrt w\,|0\rangle+
e^{i(\theta+\phi)}\sqrt u\,|1\rangle\right)\\
&\quad\otimes\left(|0\rangle+
e^{i\theta}\sqrt{v/w}\,|1\rangle\right).
\end{aligned}
```

The single-excitation amplitudes share the same power of $`e^{i\theta}`$. All interference across different totals vanishes. The result is $`\rho_\phi+x|11\rangle\langle11|`$. Tensor $`n`$ copies of this separable operator at the same $`\phi`$ and then average $`\phi`$. The expansion contains the true block state plus positive terms of total trace $`(1+x)^n-1`$.

For a lower bound, test consecutive disjoint dyads for one excitation at each node. Each trial succeeds with probability $`2uv`$ at every fixed phase and produces a perfect Bell pair. The trials are conditionally independent and their probabilities do not depend on $`\phi`$. Stop at the first success and retain that pair until the end. Otherwise keep just the first raw qubit of the next dyad between arrivals. This uses one retained qubit per node, two raw slots while processing a dyad and enough time for classical coordination. An unpaired last herald is discarded.

```math
1-(1-2uv)^{\lfloor n/2\rfloor}
\le S_n\le \min\{1,(1+x)^n-1\}.
```

Let $`q`$ vary with block size. As $`n\to\infty`$ with $`nq^2\to0`$, we have $`w\to1`$ and $`nx\to0`$ since $`uv\le q^2/4`$. The lower bound is asymptotic to $`2\lfloor n/2\rfloor uv`$ and the upper to $`nx`$. Both are asymptotic to $`nuv`$. For example, $`q=c/n`$ at fixed $`c\gt0`$ and balanced amplitudes gives $`S_n\sim c^2/(4n)`$. The bounds leave the general finite sequential optimum and the [drifting three-herald comparison](robustness.md#using-all-three-pairs) open.
