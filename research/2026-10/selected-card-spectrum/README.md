# Fourier bounds from selected-card marginals

The October 10 discussion derives a low-degree Fourier estimate from the forward and reverse projected total-variation inequalities in Morris, Rogaway and Stegers, *How to Encipher Messages on a Small Domain: Deterministic Encryption and the Thorp Shuffle*, Theorem 1 and Corollary 4 (2009). The derivation uses only the two uniform marginal bounds and the decomposition of the ordered-tuple permutation representation.

Run `python3 check_marginals.py` to enumerate the four- and eight-card switch permutations, their signs, and the exact four-card projected operators.

## The central theorem

The paper's Theorem 1 (pages 6–9) proves that, for the positions of $q$ selected cards, after $r(2d-1)$ rounds,

```math
\boxed{
\left\|\mathcal L(X_{r(2d-1)})-\pi_q\right\|_{\mathrm{TV}}
\le
\frac{q}{r+1}
\left(\frac{4dq}{N}\right)^r.
}
```

Here $\pi_q$ is the uniform distribution on ordered $q$\-tuples of distinct positions.

### 1. A rigorous low-degree Fourier estimate

The paper proves the same projected mixing estimate for the time-reversed Thorp shuffle (Corollary 4, page 10).

Combining the forward and reverse estimates gives the following useful corollary.

**Spectral corollary.** Let $\mu_t$ be the distribution of the full Thorp permutation after $t=r(2d-1)$ rounds. Let $\lambda\vdash N$ be a nontrivial partition satisfying $\lambda_1\ge N-q$. Then

```math
\boxed{
\|\widehat{\mu_t}(\lambda)\|_{\mathrm{op}}
\le
\frac{2q}{r+1}
\left(\frac{4dq}{N}\right)^r.
}
```

Here is the derivation:

1. Consider the Markov operator $P_t$ on ordered injections of $q$ distinct labels into the $N$ positions.
2. Theorem 1 bounds the total variation distance of every row of $P_t$ from uniform by $\delta$. Reverse Thorp gives the corresponding column bound.
3. Schur's test therefore gives $`\|P_t-J\|_{2\to2}\le2\delta`$, where $J$ projects onto constants.
4. Every Specht module $S^\lambda$ with $\lambda_1\ge N-q$ occurs in the permutation representation on ordered $q$\-tuples. Restricting $P_t-J$ to such a nontrivial constituent proves the estimate.

In particular, taking $r=1$ gives

```math
\boxed{
\|\widehat{\mu_{2d-1}}(\lambda)\|_{\mathrm{op}}
\le \frac{4dq^2}{N},
\qquad \lambda_1\ge N-q.
}
```

Thus, for $q=N^{1/2-\varepsilon}$, all nontrivial representations with at most $q$ boxes below their first row already have vanishing Fourier operator norm after $2d-1$ rounds.

This is a concrete result we can import into the Fourier component of our analysis. It handles the low-level representation sector without the more elaborate coordinate-sweep machinery.

It does **not** control the high-dimensional representations that dominate the difficulty of full-permutation mixing.

### 3. The sign representation is already handled

An elementary consequence of the shuffle's definition is that the sign of the permutation is exactly unbiased after one round.

Each round is a deterministic permutation composed with independently selected switches on $N/2$ disjoint pairs. Consequently,

```math
\mathbb E[\mathop{\mathrm{sgn}}\nolimits(\sigma_t)]=0
\qquad(t\ge1).
```

This is useful because the partial-permutation-to-Fourier transfer theorem in the recent work requires control of the sign representation separately. For the *unconditional Thorp permutation law*, that condition follows immediately.

Conditional parity estimates after revealing trajectories are a different matter; the observation alone does not establish those.
