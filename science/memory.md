# How much memory does a third herald need?

[Source model](model.md) · [Count receiver](receiver.md) · [Checks](../verification/README.md)

Both receivers use all three heralds. The difference is how many qubits survive at each node between the second and third arrivals. At $`q=0.8`$, compressing the first two inputs to one qubit per node reduces the best probability of a perfect Bell pair from **48% to 35.2%**. The loss comes entirely from triples of genuine links.

## Exact comparison

Each herald independently supplies $`|00\rangle`$ with probability $`1-q`$ or $`(|01\rangle+e^{i\phi}|10\rangle)/\sqrt 2`$ with probability $`q`$, where $`0\lt q\lt 1`$. The **same** uniform, unknown phase applies to the whole triple. Neither node knows the source labels. There is no phase record, preshared entanglement or extra quantum input. Ideal local operations, classical communication and storage are available. After correction, all accepted outputs together must give the pure target $`|\Phi^+\rangle`$. Each offered triple delivers at most one pair.

| Quantum memory at each node just before arrival three | Optimal success per triple |
| --- | --- |
| One qubit, including all retained ancillas | $`q^2(3-q)/4`$ |
| Both earlier qubits | $`3q^2/4`$ |

The difference is $`q^3/4`$. Both models allow arbitrary classical records. The one-qubit receiver can hold two raw inputs while it processes arrivals one and two. Its announcement must reach the other node before the third input is admitted. Temporary workspace discarded within either stage and communication time are unrestricted. The table measures memory **between stages**. A physical device also needs a budget for workspace and latency.

The full-storage method and probability come from [Broadfoot, Dorner and Jaksch, Eqs. (16)–(18)](https://arxiv.org/pdf/0912.3214). Flipping Bob's raw bits gives their product error and correlated genuine component. Their accepted alternatives have the same excitation count and therefore the same phase. Below we prove optimality on the phase-averaged source and determine the exact cost of the memory restriction.

## Which inputs can succeed?

For each genuine subset, averaging over the common phase removes coherence between different excitation counts at Alice. Conditional on a count, the state is an equal superposition of its assignments. These components describe the state even when a receiver never measures a count.

For upper bounds, allow separable operations. Each branch of local operations and classical communication has a refinement into product Kraus operators, by composing the local operators along its history. Include the final corrections in those operators. Every successful product operator must take each pure component of positive weight to a multiple of the target or zero. Otherwise the accepted density matrix would have weight outside the target line. In particular, every supported product component must map to zero.

Two genuine links can contribute only when each node has one excitation. Write $`|r\rangle`$ for a local string with its single excitation at position $`r`$. The state for the genuine pair $`r,s`$ is

```math
|\Psi_{rs}\rangle =
\frac{|r\rangle|s\rangle+|s\rangle|r\rangle}{\sqrt 2}.
```

Each of the three pairs has unconditional weight $`q^2(1-q)/2`$ in this sector. Three genuine links have two entangled sectors, with joint counts $`(1,2)`$ and $`(2,1)`$, each of weight $`3q^3/8`$. All other components are products.

## Extracting a hidden pair

**A single product Kraus operator can succeed on at most one of the three hidden pairs.** Let $`u_r,v_r`$ be its local output columns on input $`|r\rangle`$. In coefficient-matrix notation, where a product vector has matrix $`u v^{\mathsf T}`$, the Bell condition is

```math
u_r v_s^{\mathsf T}+u_s v_r^{\mathsf T}=c_{rs}I_2.
```

The success weight on the normalized pair is $`|c_{rs}|^2`$. Suppose $`c_{12}\ne 0`$. Each side's first two columns form a basis. Write $`u_3=a u_1+b u_2`$ and $`v_3=c v_1+d v_2`$. Comparing the coefficients of the four outer products in the other two equations gives $`a+c=0`$, $`b=d`$, $`b+d=0`$ and $`a=c`$. Both third columns vanish. Relabeling proves the claim for every pair.

For that one pair, determinants, the column norm bound and the arithmetic–geometric mean inequality give

```math
\begin{aligned}
|c_{rs}|^2
&=|\det[u_r,u_s]|\,|\det[v_r,v_s]|\\
&\le \tfrac12\big(\|u_r\|^2\|v_r\|^2+\|u_s\|^2\|v_s\|^2\big).
\end{aligned}
```

The two terms in parentheses are the branch probabilities on hypothetical diagonal inputs $`|r\rangle|r\rangle`$ and $`|s\rangle|s\rangle`$. Trace nonincrease applies to each of these inputs even though the source never sends it. Summing over branches and pairs therefore gives at most $`3/2`$. Averaging over the three hidden pairs gives at most $`1/2`$.

Alice attains this bound with the three pair projectors, each divided by $`\sqrt 2`$ as a Kraus operator. Every position occurs twice, so the effects sum to identity. Bob projects onto her announced pair. Both pass precisely on the correct pair, with probability $`1/2`$, and Bob reverses his labels to decode. For a uniform hidden pair among $`n\ge 2`$ positions, applying the column argument to each extra position bounds the sum by $`n/2`$. Dividing each pair projector by $`\sqrt{n-1}`$ attains the average bound $`1/(n-1)`$ in this sector.

With full storage use this measurement for counts $`(1,1)`$. The [minority-position filter](receiver.md#protocol) accepts every input from the two entangled three-genuine sectors. These steps meet the full upper bound

```math
P_{\mathrm{full}}=\frac{3q^2(1-q)}4+\frac{3q^3}4=\frac{3q^2}4 .
```

With more heralds, a node can retain several candidate pairs in the same announcement. The [pattern receiver](hidden-positions.md) uses this observation to recover the full-storage optima through five heralds.

## Keeping one qubit

Label the first two local strings $`x=00`$, $`i=10`$, $`j=01`$ and $`z=11`$. Alice projects onto one of the following two-dimensional subspaces with amplitude $`1/\sqrt 2`$, encodes the selected space in one qubit and announces its label. The remaining effect rejects $`z`$. Each of $`x,i,j`$ occurs twice, so the measurement is complete.

| Alice's subspace | Processing | Success contribution |
| --- | --- | --- |
| $`\{i,j\}`$ | Bob projects onto the same subspace. Decode the opposite placements as a Bell pair, store it and ignore the third link. | $`q^2/4`$ |
| $`\{x,i\}`$ | Alice's second bit is zero. Both discard link two and use the equal-count filter on links one and three. | $`(1-q/2)q^2/4`$ |
| $`\{x,j\}`$ | Exchange links one and two in the preceding rule. | $`(1-q/2)q^2/4`$ |

The first branch gets half of the usual dyad success. In the second, Alice's second bit is zero with probability $`1-q/2`$ independent of the phase. The filter on the other two links has success $`q^2/2`$, and the squared amplitude of the announced projection contributes another factor $`1/2`$. The third branch has the same weight. Summing gives $`q^2(3-q)/4`$.

## Converse for arbitrary compression

Allow any separable instrument on the first two links with a qubit output per node. Give both parties its refined classical outcome. Then allow any separable instrument on the retained qubits and the third link, conditional on that outcome. This relaxation includes adaptive local protocols. Ancillas discarded within a stage can be included in the Kraus refinement.

Fix a first-stage product Kraus operator $`A\otimes B`$. Set $`a_r=A|r\rangle`$ and $`b_r=B|r\rangle`$ for $`r=x,i,j,z`$. Juxtaposition denotes tensor product. Trailing bits give the third link in Alice–Bob order. Define

```math
\begin{aligned}
M&=a_i b_j+a_j b_i,\\
U&=a_x b_z|10\rangle+M|01\rangle,\\
V&=a_z b_x|01\rangle+M|10\rangle .
\end{aligned}
```

For instance, in $`U`$ Alice has one excitation. It is either on the last link or on one of the first two links. Thus $`U,V`$ are the unnormalized images of the entangled three-genuine sectors. Each outer product has coefficient $`q^3/8`$. Let $`C\otimes D`$ range over corrected success operators in the second stage. Write $`C_t w=C(w\otimes |t\rangle)`$ and likewise for $`D_t`$.

We will prove

```math
\sum_{C,D}\big(\|(C\otimes D)U\|^2+\|(C\otimes D)V\|^2\big)
\le 2\|M\|^2 .
```

The key estimate is that a Bell vector of norm $`s`$ has distance at least $`s/\sqrt 2`$ from any product vector. Indeed its largest overlap with a unit product vector is $`s/\sqrt 2`$, and one can minimize over the length of the product vector. So when a Bell output is a product vector plus a remainder $`R`$, its squared norm is at most $`2\|R\|^2`$.

### Both vacuum columns vanish

If $`a_x=b_x=0`$, both input vectors have norm $`\|M\|`$. Trace nonincrease gives the bound.

### One vacuum column vanishes

Take $`a_x\ne 0`$ and $`b_x=0`$. A nonzero Bell output from $`V=M|10\rangle`$ would require both $`C_1,D_0`$ to be invertible. Yet each hidden pair containing the third link would map, up to normalization, to the product $`(C_1a_x)(D_0b_r)`$ for $`r=i,j`$. Both products must vanish, forcing $`b_i=b_j=0`$ and hence $`M=0`$. This rules out acceptance of $`V`$.

For $`U`$ use the distance estimate with remainder $`(C_0\otimes D_1)M`$. Trace nonincrease on $`M|01\rangle`$ gives the bound after summing. Exchanging parties also exchanges $`U,V`$ and handles the other case.

### Neither vacuum column vanishes

Consider any second-stage branch accepting $`U`$ with nonzero amplitude. Its product term $`(C_1a_x)(D_0b_z)`$ cannot vanish. Otherwise producing a Bell vector from $`M`$ alone would require invertible $`C_0,D_1`$, accepting the forbidden product $`a_x b_x|01\rangle`$ from the third link alone.

Now $`C_1a_x`$ and $`D_0b_z`$ are nonzero. The branch must reject $`a_x b_x|10\rangle`$ from a sole genuine third link, and $`a_x b_z|00\rangle`$ from two genuine first links with both excitations at Bob. Therefore

```math
C_0a_x=D_0b_x=0 .
```

Exchanging parties gives the same conclusion for every branch that accepts $`V`$.

**A constraint on the first stage.** If every branch rejects both vectors we are done. Otherwise choose a branch accepting $`U`$, exchanging parties if needed. The range of $`C_0`$ has dimension one and is independent of $`C_1a_x`$ because the output is entangled. Some $`C_0a_r`$ with $`r=i,j`$ is nonzero.

Also $`D_1b_x\ne 0`$. If it vanished, the two hidden-pair equations involving the last link would reduce to products, forcing $`D_0b_i=D_0b_j=0`$. Since $`D_0b_z\ne 0`$, the kernel of $`D_0`$ is the line spanned by $`b_x`$. Both $`b_i,b_j`$ would then lie on this line, annihilating $`(C_0\otimes D_1)M`$. This would leave a product output.

The image of the hidden pair linking position $`r`$ to the third arrival is proportional to

```math
(C_0a_r)(D_1b_x)+(C_1a_x)(D_0b_r).
```

Its first term is nonzero. Its Alice factor is independent of $`C_1a_x`$, so cancellation is impossible. The [one-pair argument](#extracting-a-hidden-pair) forces $`C_0a_s=D_0b_s=0`$ at the remaining position $`s`$. Thus $`a_s`$ lies in the line of $`a_x`$ and $`b_s`$ in that of $`b_x`$. This conclusion about the first-stage vectors holds independently of which second-stage branch is considered next.

**The two sectors use orthogonal parts of the same vector.** Let $`P,Q`$ project onto the orthogonal complements of $`a_x,b_x`$ respectively. The constraint gives $`(P\otimes Q)M=0`$ because each term of $`M`$ contains either $`a_s`$ or $`b_s`$. Hence

```math
\begin{aligned}
M_U&=(P\otimes I)M,\qquad M_V=(I\otimes Q)M,\\
\|M_U\|^2+\|M_V\|^2&\le \|M\|^2 .
\end{aligned}
```

Indeed these are the components in the mutually orthogonal ranges of $`P\otimes(I-Q)`$ and $`(I-P)\otimes Q`$. On each branch accepting $`U`$ the remainder equals $`(C_0\otimes D_1)M_U`$ because $`C_0a_x=0`$. For $`V`$ use $`(C_1\otimes D_0)M_V`$ because $`D_0b_x=0`$. Apply the distance bound, then trace nonincrease separately on $`M_U|01\rangle`$ and $`M_V|10\rangle`$. This proves the claimed sum bound.

### Summing the outcomes

Across first-stage outcomes, the sum of $`\|M\|^2`$ is at most two by applying the first instrument to $`|i\rangle|j\rangle+|j\rangle|i\rangle`$. The same estimates apply with integrals for continuous records. The three-genuine contribution is therefore at most $`4q^3/8`$. The two stages together are separable on the three inputs, so the hidden-pair bound still applies. We obtain

```math
P_{\mathrm{one}}\le\frac{3q^2(1-q)}4+\frac{q^3}2
=\frac{q^2(3-q)}4 .
```

The [one-qubit receiver](#keeping-one-qubit) achieves equality. It attains the optimal average over hidden pairs and recovers half of the genuine triples.

## Unequal genuine amplitudes

Let Alice be the endpoint with smaller excitation probability $`0\lt p\le 1/2`$. Use the same genuine state $`\sqrt{1-p}|01\rangle+e^{i\phi}\sqrt p |10\rangle`$ on each genuine link. Then

```math
\begin{aligned}
P_{\mathrm{full}}&=3q^2p(1-p),\\
P_{\mathrm{one}}&=q^2p(1-p)(3-2qp).
\end{aligned}
```

The full-storage construction is again [Eq. (18) of Broadfoot et al.](https://arxiv.org/pdf/0912.3214), with their genuine probability $`\lambda=q`$ and larger Schmidt weight $`\alpha=1-p`$. Each hidden pair now has mass $`2q^2(1-q)p(1-p)`$ and the same normalized vector. Their total success is at most $`3q^2(1-q)p(1-p)`$.

Let $`s_U,s_V`$ denote total accepted squared norms for the two unnormalized three-genuine vectors summed over all outcomes. Each is at most three by trace nonincrease. Full storage attains both. With one retained qubit the preceding argument still gives $`s_U+s_V\le 4`$ because the set of pure components is unchanged. Their weighted contribution is

```math
\begin{aligned}
&q^3p(1-p)\big[(1-p)s_U+p s_V\big]\\
&\quad = q^3p(1-p)\big[(1-2p)s_U+p(s_U+s_V)\big]\\
&\quad \le q^3p(1-p)(3-2p).
\end{aligned}
```

The same one-qubit instrument attains the resulting total upper bound. Its first branch contributes $`q^2p(1-p)`$ and each later branch contributes $`(1-qp)q^2p(1-p)`$. For unequal amplitudes it matters which node announces first.

## Phase drift and imperfect delivery

The converse needs the product components supplied by $`0\lt q\lt 1`$. At $`q=1`$ some disappear. With drift, an unknown phase difference can leave the acceptance rate unchanged while destroying the Bell coherence. For example, shifting the middle phase by $`\pi`$ at $`q=0.8`$ gives the full receiver success $`12/25`$ but unnormalized Bell overlap only $`4/25`$. Its accepted fidelity is $`1/3`$.

For fixed $`q`$ in the open interval, the memory gap persists for sufficiently small allowed infidelity and input perturbations whenever the full receiver still meets the target. To see this, normalize each first-stage product Kraus factor to unit Frobenius norm, separating a nonnegative squared weight. Pair it with a separable trace-nonincreasing second-stage success map. The set of pairs consisting of the first-stage effect and the composed success Choi matrix is compact before mixing. This follows from finite dimensionality, continuity, and closedness and boundedness of the allowed maps. Each normalized effect has trace one, so the sum of weights is at most 16, the two-link input dimension. The weighted convex hull with this cap is compact, as is its subset with summed effects at most identity. This relaxation satisfies the same exact proof. If input states converged in trace norm to the ideal triple and accepted errors tended to zero while success stayed above the one-qubit bound by a fixed margin, a convergent subsequence would contradict the exact bound. The full receiver's success is continuous in its input. This argument gives no numerical tolerance.

For a [noisy delivery calculation](robustness.md#using-all-three-pairs) we evaluate the full receiver under both false-click types and finite storage. The optimal sequential probability at that noisy operating point remains open.
