# Cycle lengths conditional on the total cycle count

Working notes. The finite formulas follow from counting permutations. The stated limits require the cited conditioning and limit theorems, including local estimates in the regime of the conditioning event. The checker verifies the finite formulas.

## 7. Random-permutation cycles conditioned on their total number

[Original MathOverflow question](https://mathoverflow.net/questions/431223/asymptotic-cycle-structure-in-a-random-permutation-given-total-number-of-cycle) · October 2022.

This question is particularly relevant to our Poisson–Dirichlet and Luce–Tsetlin work, but it has substantially more classical theory behind it than questions 1 and 3.

Let $C_j$ count the cycles of length $j$, and write

$$
K_n=\sum_{j=1}^n C_j.
$$

### Exact conditional law

Let $\left[{n\atop k}\right]$ denote an unsigned Stirling number of the first kind.

The exact distribution is

```math
\boxed{
\Pr(C_j=c_j,\ 1\le j\le n\mid K_n=k)
=
\frac{n!}{\left[{n\atop k}\right]}
\prod_{j=1}^n\frac1{j^{c_j}c_j!},
}
```

subject to

$$
\sum_j jc_j=n,\qquad \sum_jc_j=k.
$$

This follows immediately from the exponential formula for permutations and answers the finite-dimensional enumeration part of the question.

A more useful identity concerns factorial moments. For nonnegative integers $a_1,\ldots,a_b$, put $a=\sum_j a_j$ and $s=\sum_jja_j$. Then

```math
\boxed{
\mathbb E\left[
\prod_{j=1}^b(C_j)_{a_j}\mid K_n=k
\right]
=
\left(\prod_{j=1}^b j^{-a_j}\right)
\frac{\Pr(K_{n-s}=k-a)}
{\Pr(K_n=k)}.
}
```

This identity reduces asymptotic questions to ratios of Stirling-number probabilities.

### Conditional Poisson–Dirichlet theorem

A natural regime is

$$
\frac{k_n}{\log n}\longrightarrow\theta\in(0,\infty).
$$

The resulting asymptotic law is:

```math
\boxed{
(C_1,\ldots,C_b)\mid K_n=k_n
\xrightarrow{\mathcal D}
\bigotimes_{j=1}^b\mathop{\mathrm{Pois}}\nolimits(\theta/j)
}
```

for every fixed $b$.

Moreover, if $L_1^{(n)}\ge L_2^{(n)}\ge\cdots$ are the ordered cycle lengths, then

```math
\boxed{
\left(\frac{L_i^{(n)}}n\right)_{i\ge1}
\ \Big|\ K_n=k_n
\xrightarrow{\mathcal D}\mathop{\mathrm{PD}}\nolimits(\theta).
}
```

The small-cycle and normalized macroscopic-cycle limits are jointly independent.

A proof can be organized directly from the factorial-moment identity. Choose an Ewens tilting parameter $\theta_n\to\theta$ so that the expected cycle count is $k_n$. The Ewens measure gives each permutation weight proportional to $\theta_n^{K_n}$, so conditioning on $K_n=k_n$ eliminates the tilt exactly.

A local central limit theorem then gives, for fixed $s,a$,

$$
\frac{\Pr(K_{n-s}=k_n-a)}
{\Pr(K_n=k_n)}
\longrightarrow\theta^a.
$$

This yields the independent Poisson limits.

For macroscopic cycles occupying fractions $x_1,\ldots,x_a$, the corresponding probability ratio has limit

$$
\theta^a(1-x_1-\cdots-x_a)^{\theta-1}.
$$

Combined with the cycle-counting factors $1/j$, this produces the factorial correlation densities

$$
\boxed{
\frac{\theta^a}{x_1\cdots x_a}
(1-x_1-\cdots-x_a)^{\theta-1},
\qquad \sum x_i<1,
}
$$

which characterize $`\mathop{\mathrm{PD}}\nolimits(\theta)`$. The boundary is handled by truncation and the standard moment bounds.

These deductions are consistent with the established Ewens and Poisson–Dirichlet framework. Related exact-cycle-conditioning techniques also appear in the September 2026 preprint [Spectral extremes under exact cycle conditioning](https://arxiv.org/abs/2609.13331), which studies a more specialized permutation-matrix statistic.

### Conditioning on the number of short cycles

The question also considers conditioning on

$$
K_M=\sum_{j\le M}C_j.
$$

There is an exact coefficient formula for this as well. Define

$$
h_q^{>M}=[z^q]\exp\left(\sum_{j>M}\frac{z^j}{j}\right).
$$

For specified $c_1,\ldots,c_M$, with $s=\sum_{j\le M}jc_j$, their joint probability is

```math
\Pr(C_1=c_1,\ldots,C_M=c_M)
=
h_{n-s}^{>M}
\prod_{j=1}^M\frac1{j^{c_j}c_j!}.
```

Restricting to $\sum c_j=k$ and normalizing gives the exact law conditional on $K_M=k$.

When $M$ is small relative to $n$, the familiar independent-Poisson approximation suggests a particularly simple description:

```math
\boxed{
(C_1,\ldots,C_M)\mid K_M=k
\ \approx\space
\mathop{\mathrm{Multinomial}}\nolimits
\left(k;\frac1{H_M},\frac1{2H_M},\ldots,\frac1{MH_M}\right).
}
```

For fixed $M,k$, this approximation becomes exact asymptotically. It also holds in growing windows under the usual quantitative short-cycle Poisson approximations and a condition ensuring that the error remains small after conditioning; for example, a sufficient conservative regime is $M\sqrt{\log M}=o(n)$ with $k=H_M+O(\sqrt{H_M})$.

**Assessment:** Question 7 has a satisfactory classical solution for the principal logarithmic-cycle regime. Its strongest research opportunities lie in atypical or growing conditioning regimes, quantitative uniformity, and transfer to nonuniform permutation laws—not in the unconditioned Ewens formulas themselves.
