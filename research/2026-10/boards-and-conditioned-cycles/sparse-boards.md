# Which sparse boards maximize the permutation hit tail?

The October argument proposes an asymptotic classification. Its high-degree cutoff estimate remains a proof obligation. The finite three-cell counterexample and the rook-count identity can be checked separately. [Original question](https://mathoverflow.net/questions/374584).

Let $A_n\subseteq[n]^2$, with $|A_n|=\lfloor\alpha n\rfloor$, $0\le\alpha\le1$, and let $\pi$ be uniformly random. Put

```math
X_n=|\{i:(i,\pi(i))\in A_n\}|.
```

The question conjectures that, for every fixed integer $r\ge2$,

```math
\max_{|A_n|=\lfloor\alpha n\rfloor}
\Pr(X_n\ge r)
\longrightarrow
\Pr(\mathop{\mathrm{Pois}}\nolimits(\alpha)\ge r).
```

The following proof sketch proposes a classification of sparse permutation-hit laws.

### Proposed structural theorem

For any sequence of boards with $|A_n|/n\to\alpha$, every subsequential weak limit of $X_n$ has the form

$$
\boxed{
X_\infty\ \overset d=\space
Z+\sum_{i\ge1}B_i,
}
$$

where all variables on the right are independent,

```math
Z\sim\mathop{\mathrm{Pois}}\nolimits(\lambda),\qquad
B_i\sim\mathop{\mathrm{Ber}}\nolimits(p_i),
```

and

$$
\lambda+\sum_i p_i=\alpha.
$$

The mechanism is straightforward:

- Rows or columns containing a positive fraction of all $n$ possible cells produce Bernoulli components.
- The remaining, diffuse cells produce a Poisson component.
- A row and column of macroscopic degree overlap in at most one cell, so their overlap is negligible in the $n\to\infty$ limit.

Here is a coefficient-based proof outline.

Let $R_j(A_n)$ be the number of placements of $j$ nonattacking rooks on the board. The factorial moments satisfy

$$
\mathbb E\binom{X_n}{j}=\frac{R_j(A_n)}{(n)_j}.
$$

After arranging row and column degrees in decreasing order and passing to a subsequence, let $p_i$ denote the limiting degree divided by $n$ for each macroscopic row or column. Then, for fixed $j$,

```math
\frac{R_j(A_n)}{(n)_j}
\longrightarrow
[t^j]\,
e^{\lambda t}\prod_{i\ge1}(1+p_it).
```

To justify this, first retain finitely many high-degree rows and columns. Collisions between these retained stars are represented by the factors $1+p_it$. Every remaining row and column has small normalized degree, making collisions among diffuse edges negligible. Letting the degree cutoff tend to zero gives the product. The factorial-moment bounds provide tightness and justify passage to the distributional limit.

The limiting probability-generating function is therefore

$$
\mathbb E z^{X_\infty}
=e^{\lambda(z-1)}
\prod_{i\ge1}\bigl(1+p_i(z-1)\bigr).
$$

The remaining step is a uniform error bound while removing high-degree rows and columns.

### Sharp upper tail

The remaining ingredient is Hoeffding's comparison theorem for Poisson-binomial distributions.

If $Y$ is a sum of independent Bernoulli variables with mean $\mu$, and $r-1\ge\mu$, then its upper tail at $r$ does not exceed that of the equal-parameter binomial with the same mean. Splitting the Poisson component into increasingly many small Bernoulli variables gives

```math
\Pr(X_\infty\ge r)
\le\Pr(\mathop{\mathrm{Pois}}\nolimits(\alpha)\ge r)
```

whenever $r-1\ge\alpha$. See the 2023 survey by Tang and Tang, Theorem 2.1.

Since $\alpha\le1$ and $r\ge2$, the condition is automatically satisfied.

Finally, take $A_n$ to be a partial permutation matrix with $\lfloor\alpha n\rfloor$ cells. Its hit count converges to $`\mathop{\mathrm{Pois}}\nolimits(\alpha)`$, so equality is asymptotically attained.

Thus

```math
\boxed{
\lim_{n\to\infty}
\max_{|A_n|=\lfloor\alpha n\rfloor}
\Pr(X_n\ge r)
=
1-e^{-\alpha}
\sum_{j=0}^{r-1}\frac{\alpha^j}{j!}.
}
```

This tail limit is conditional on the cutoff argument above.

### A qualification: finite-$`n`$ extremality is false

For $n=3$, take

```math
A=\{(2,3),(3,1),(3,2)\}.
```

Then

$$
\Pr(X_A\ge2)=\frac13,
$$

whereas for the three diagonal cells,

$$
\Pr(X_{\mathrm{diag}}\ge2)=\frac16.
$$

Therefore the partial permutation matrix need not maximize the tail for finite $n$, even though it is asymptotically optimal.
