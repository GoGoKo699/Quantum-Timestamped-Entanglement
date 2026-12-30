# When one herald is much more reliable

Keep the [static common phase and full local storage](hidden-positions.md). Allow independent genuine-link probabilities $`q_i\in(0,1)`$ known to the parties. Keep the amplitude parameter $`p\in(0,1)`$ common to all links. A genuine label holds $`\sqrt{1-p}|01\rangle+e^{i\phi}\sqrt p|10\rangle`$, and a false one holds vacuum. No one knows which labels are genuine. The task is to deliver one perfect standard Bell pair by local operations and classical communication.

## A solvable family

Condition on one excitation at Alice and one at Bob. Put $`r_i=q_i/(1-q_i)`$ and $`Z=\sum_{i\lt j}r_i r_j`$. The hidden pair $`\{i,j\}`$ has probability $`r_i r_j/Z`$. In the local position registers its state is

```math
|\psi_{ij}\rangle=(|i,j\rangle+|j,i\rangle)/\sqrt{2}.
```

Exactly two labels must be genuine. Their two possible orientations have equal amplitude and the same phase. The sector occurs with probability $`2p(1-p)Z\prod_i(1-q_i)`$.

Let label zero have odds $`A`$ and the remaining $`d=k^2`$ labels have odds $`b`$, with $`k`$ a positive integer and $`A\ge k b`$. The optimal conditional success probability is

```math
P_*=\frac{k A b}{d A b+\binom d2 b^2}.
```

The high-probability label can participate in every candidate pair. The cost is a factor $`1/k`$ in the success conditional on any such pair.

## Keep the two orientations coherent

Alice announces a size-$`k`$ subset $`S`$ of the $`d`$ ordinary labels. For each possible announcement her diagonal Kraus operator has amplitudes

```math
K_S(0)=\binom dk^{-1/2},\qquad
K_S(j)=\mathbf 1_{\{j\in S\}}\binom{d-1}{k-1}^{-1/2}
\quad (j\ne0).
```

A given ordinary label lies in exactly $`\binom{d-1}{k-1}`$ subsets. The squared operators therefore sum to identity. Bob rejects positions outside $`\{0\}\cup S`$ with a projective test. If the test passes he announces $`j\in S`$ with diagonal Kraus operator $`|j\rangle\langle j|+k^{-1/2}|0\rangle\langle0|`$. Summing the effects gives the projector onto his surviving subspace. Alice checks membership in $`\{0,j\}`$ and reports the final success flag.

An accepted pair must be $`\{0,j\}`$ because the two positions are distinct. Its orientations acquire amplitudes $`1/\sqrt{\binom dk}`$ and $`1/\sqrt{k\binom{d-1}{k-1}}`$. These are equal since $`d=k^2`$. Both nodes can decode to qubits with opposite conventions. The number of acceptable subsets for this pair divided by $`\binom dk`$ equals $`k/d=1/k`$. Summing over all $`d`$ special pairs proves attainability.

## Bound all choices of receiver at once

Let $`T_{ij}=T_{ji}`$ be the acceptance probability on $`|\psi_{ij}\rangle`$ and put $`T_{ii}=0`$. Every component with nonzero acceptance must output the desired pure state after correction. Otherwise a positive mixture with strictly positive weights could not have that pure output.

For every nonnegative vector $`x`$ use the same independent uniform phases at both ends in the unnormalized product

```math
\left(\sum_i\sqrt{x_i}e^{i\theta_i}|i\rangle\right)^{\otimes 2}.
```

Averaging its outer product leaves $`2x_i x_j|\psi_{ij}\rangle\langle\psi_{ij}|`$ for each unordered pair and $`x_i^2|i,i\rangle\langle i,i|`$ for each diagonal label. On the accepted output take twice the unnormalized Bell overlap minus the trace. This linear score is nonpositive for a separable input, by the product-state Bell overlap bound. Its value on a unit-trace diagonal component is at least $`-1`$. Hence

```math
x^{\mathsf T} T x\le x^{\mathsf T}x .
```

Entrywise absolute values extend the inequality to real vectors because $`T`$ has nonnegative entries. Compress $`T`$ to the special coordinate and the unit uniform vector on the other labels. The resulting matrix $`\left(\begin{smallmatrix}0&u\\u&v\end{smallmatrix}\right)`$ lies below identity, so $`u,v\ge0`$ and $`u^2+v\le1`$. Writing $`c=A/(k b)\ge1`$ gives

```math
2 Z P=r^{\mathsf T}T r=d b^2(2cu+v)
\le d b^2(2cu+1-u^2)\le 2c d b^2.
```

The last quadratic increases up to $`u=1`$ on the feasible interval. This proves the claimed optimum for arbitrary rounds of communication.

## Consequences and checks

Pairing disjoint labels in advance and testing each pair for one excitation at each end succeeds at best with probability $`[A b+\lfloor(d-1)/2\rfloor b^2]/Z`$. Only the actual hidden pair can pass. At $`k=2`$ and $`A=2b`$ the denominator is $`14b^2`$, so the respective probabilities are $`4/14`$ and $`3/14`$. At $`k=1`$ both succeed with certainty.

For fixed $`k`$ and $`A/b\ge k`$ fixed as $`b\downarrow0`$, the optimal success per **offered block** is $`2p(1-p)k A b+O(b^3)`$. Three or more genuine labels have probability $`O(b^3)`$. For at most two genuine labels every other count sector is separable, and averaging the unknown uniform phase removes coherence across counts. Multiplying the conditional optimum by the sector probability gives this expansion.

[Broadfoot, Dorner and Jaksch](https://arxiv.org/abs/0912.3214) provide context for distillation from imperfect links. The [equal-odds analysis](hidden-positions.md) uses a uniform separable comparison. Here varying all the weights in that comparison constrains the individual acceptances of a single receiver. The result leaves unrestricted odds, higher sectors and the [three-herald phase diffusion problem](robustness.md) open.

## Reproduce the finite check

From the repository root use Python 3.10 or newer. Run the [standard-library calculation](../verification/check_unequal_heralds.py) with `python3 verification/check_unequal_heralds.py`. Its final line ends in `OK`. The enumeration verifies all ten hidden pairs and the fixed-pair benchmark for five labels. The separable comparison handles unrestricted communication.

[Learning route](../learning/ANCHOR_BRIDGE.md) · [Project overview](../README.md)
