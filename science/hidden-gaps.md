# What is a timestamp worth in a sparse stream?

[Overview](../README.md) · [Starting result](stream.md) · [Finite check](../verification/check_hidden_gaps.py)

## Remove the clock from the receiver

Take the [Brownian stream](stream.md) with every herald genuine. Deliver only the ordered block of n pairs. The initial phase is uniform and the n−1 waiting times are independent exponentials of rate λ. No arrival times, duration, clock correlated with the waits, or intermediate access are supplied. The receiver uses unrestricted LOCC and must produce a fixed number of ebits with unconditional error tending to zero. Convert the limit per arrival to a rate using the mean flux λ. The source runs for n arrivals, not for a disclosed, fixed elapsed time.

Put ε=λ/D, with D the first harmonic decay rate. At small ε the optimum per arrival is

```math
\frac{\varepsilon^2}{4\ln 2}+o(\varepsilon^2).
```

Multiply by λ for the rate. With timestamps the earlier optimum is of order λε. Short waits carry a large fraction of that advantage. The statement here uses **no false links** and takes the long-block limit first.

## A finite-block entropy formula

The unknown increments are independent with Fourier coefficients rₖ=ε/(ε+k²) for nonzero integer k, by the exponential integral. Write σₘ for the corresponding averaged product of equatorial projectors on m auxiliary qubits and Yₘ=m−S(σₘ) in bits. The maximally correlated representation and separable comparison in the [stream proof](stream.md) give an upper bound by the limiting entropy deficit per arrival. Independent total-phase twirls on successive m-blocks remove the starting phases while preserving the independent internal increments, yielding identical independent maximally correlated blocks. One-way hashing attains Yₘ per block asymptotically. Superadditivity therefore gives an optimum equal to supₘ Yₘ/m.

Across any cut the mutual information of the auxiliary state is bounded by the classical mutual information of the two adjacent phases. Given those boundary values the two sides are generated independently from their respective boundary phases by the stationary Markov property. Data processing and the bound of relative entropy by chi-square give

```math
I\le\frac{\sum_{k\ne0} r_k^2}{\ln 2}\le C\varepsilon^2.
```

Here the density of the phase difference relative to uniform has square-integrable Fourier series and Parseval gives the sum. Repeated cutting now bounds the optimum between Yₘ/m and Yₘ/m+Cε²/m, uniformly in m. This bound avoids using a perturbative estimate for a growing matrix.

## The surviving first-order coherences

Fix m. In the computational basis the diagonal of 2^m σₘ is one. Entries connecting distinct total charges vanish. For equal-weight strings the entry is the product of rₖ over the interarrival gaps, where k is the running difference of the two prefix weights and r₀=1. This follows by resolving each phase into its initial value and summed increments. A single nonzero gap occurs precisely for swapping adjacent 01 and 10. Thus

```math
2^m\sigma_m=I+\varepsilon A+O_m(\varepsilon^2),
```

with A the symmetric adjacency matrix of those swaps. The average degree is (m−1)/2 by counting unlike neighbors in a uniform string. Expansion of (1+x)ln(1+x) at zero, using exact normalization to remove the linear term, gives

```math
Y_m=\frac{\varepsilon^2\,\mathrm{Tr}(A^2)}{2^{m+1}\ln 2}+O_m(\varepsilon^3)
=\frac{(m-1)\varepsilon^2}{4\ln 2}+O_m(\varepsilon^3).
```

Divide the two bounds by ε², send ε to zero at fixed m, then let m grow. In particular disjoint dyads attain just half the leading coefficient. Increasing the independently twirled block size recovers the contributions on edges crossing those dyads.
