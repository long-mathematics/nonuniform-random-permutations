# Nonuniform Random Permutations

Research manuscripts on Luce/Tsetlin permutations, move-to-front/LRU orderings, and nonuniform card shuffles, including boundary and cycle laws, Poisson--Dirichlet universality, mesoscopic cycles, permutation order, riffle and shelf shuffles, and related Thorp-shuffle calculations.

Author of the manuscripts in `papers/`: **Christopher D. Long**.

## Canonical Luce/Tsetlin repository

The canonical editing location for the Luce/Tsetlin manuscript series is [Luce/Tsetlin Permutations](https://github.com/long-mathematics/luce-tsetlin-permutations). It contains the current focused versions of the mesoscopic switching, scalar and functional Erdős--Turán, sharp logarithmic-order normal-approximation, and total-cycle Poisson/Edgeworth manuscripts, together with explicit theorem-status and dependency registers.

The Luce/Tsetlin sources and PDFs in this repository are preserved historical snapshots from commit `6178a99a8f2ee7b6416edd026e7780b9b8fa9fa0`. They remain available for provenance, but they are not independent editing targets. Changes to Papers I--IV or to the local functional Luce branch should be made in the dedicated repository. The riffle/shelf, LRU/caching, and Thorp manuscripts remain maintained here.

- [Current Luce/Tsetlin manuscript catalog](https://github.com/long-mathematics/luce-tsetlin-permutations#current-manuscripts)
- [Current Luce/Tsetlin theorem status](https://github.com/long-mathematics/luce-tsetlin-permutations/blob/main/THEOREM_STATUS.md)
- [Current Luce/Tsetlin dependency map](https://github.com/long-mathematics/luce-tsetlin-permutations/blob/main/DEPENDENCIES.md)

Within this repository, current manuscripts, preserved Luce snapshots, working branches, historical audit material, and third-party material remain separated. Compilation and finite computations are checks of the written arguments; they are not independent peer review or formal verification.

The [1 December shuffle audit](notes/shuffle-audit-2026-12-01.md) covers Papers V and VIII and incorporates the quantitative working paper into Paper V. The [30 November review and reconciliation](notes/submission-review-2026-11-30.md) covers the four additional active papers and the one-shuffle quantitative working branch. The preserved Luce sources exactly match the canonical repository's archive; no later source fix was found only here. The residual-mass paper now includes a joint increasing-convex order across all cache capacities. Submission readiness and existing arXiv/Hexagon records are tracked separately from historical audit status.

## Hexagon submissions

The table tracks the caching and shuffle papers maintained here. Each receipt identifies the submitted source commit and archive. Published versions link directly to their public Hexagon records.

| Paper | Identifier | Status | Receipt |
| --- | --- | --- | --- |
| VI, radial and power-family LRU extremality | [2612.00064v1](https://hexagonmath.org/abs/2612.00064v1) | Published | [Record](submissions/radial-lru-extremality-2612.00064v1.json) |
| VII, residual-mass transform order | [2612.00065v1](https://hexagonmath.org/abs/2612.00065v1) | Published | [Record](submissions/residual-mass-transform-order-2612.00065v1.json) |
| Cycle Universality for a Single Thorp Shuffle | [2612.00084v1](https://hexagonmath.org/abs/2612.00084v1) | Published | [Receipt](submissions/thorp-cycle-universality-2612.00084v1.json) |
| Cycle Universality for a Single Thorp Shuffle, full-order revision | [2612.00084v2](https://hexagonmath.org/abs/2612.00084v2) | Published | [Receipt](submissions/thorp-cycle-universality-2612.00084v2.json) |
| Erdős–Turán Universality after One Shuffle | [2612.00086v1](https://hexagonmath.org/abs/2612.00086v1) | Published | [Receipt](submissions/one-shuffle-universality-2612.00086v1.json) |

Papers VI and VII were submitted from the [revised caching sources](https://github.com/long-mathematics/nonuniform-random-permutations/commit/ba275573278b756a8011526d1625a8168b38131c) on 1 December 2026 UTC. The Paper VI deposit also links its [May arXiv version](https://arxiv.org/abs/2605.26107). The canonical Luce/Tsetlin repository maintains its own [manuscript catalog](https://github.com/long-mathematics/luce-tsetlin-permutations/blob/main/papers.json) and [version-specific submission receipts](https://github.com/long-mathematics/luce-tsetlin-permutations/tree/main/submissions).

## Read the papers

Rows I--IV below are preserved local snapshots whose canonical editing versions now live in the dedicated Luce/Tsetlin repository. Rows V--VIII remain current manuscripts in this repository.

| Paper | Manuscript | PDF | LaTeX |
| --- | --- | --- | --- |
| I | Boundary, Terminal, Diagonal, and Cycle Limit Laws for Luce Permutations | [Read PDF](output/pdf/luce-boundary-cycle-laws.pdf) | [Source](papers/01-luce-boundary-cycle-laws/luce-boundary-cycle-laws.tex) |
| II | Mesoscopic cycles of comparable-rate Luce permutations: a switching proof of Conjecture 13.1 | [Read PDF](output/pdf/mesoscopic-luce-cycles.pdf) | [Source](papers/02-mesoscopic-luce-cycles/mesoscopic-luce-cycles.tex) |
| III | An Erdős--Turán Law for Comparable-Rate Luce Permutations | [Read PDF](output/pdf/luce-erdos-turan.pdf) | [Source](papers/03-luce-erdos-turan/luce-erdos-turan.tex) |
| IV | A Sharp Berry--Esseen Theorem and First Edgeworth Expansion for the Erdős--Turán Law of Comparable-Rate Luce Permutations | [Read PDF](output/pdf/luce-edgeworth.pdf) | [Source](papers/04-luce-edgeworth/luce-edgeworth.tex) |
| V | Erdős--Turán Universality after One Shuffle | [Read PDF](output/pdf/one-shuffle-universality.pdf) | [Source](papers/05-one-shuffle-universality/one-shuffle-universality.tex) |
| VI | Radial Extremality for LRU Caching and the Fill--Holst Conjecture ([arXiv:2605.26107](https://arxiv.org/abs/2605.26107)) | [Read PDF](output/pdf/radial-lru-extremality.pdf) | [Source](papers/06-radial-lru-extremality/radial-lru-extremality.tex) |
| VII | Residual-Mass Transform Order for LRU Caching and the Coupon Collector | [Read PDF](output/pdf/residual-mass-transform-order.pdf) | [Source](papers/07-residual-mass-transform-order/residual-mass-transform-order.tex) |
| VIII | Cycle Universality for a Single Thorp Shuffle | [Read PDF](output/pdf/thorp-cycle-universality.pdf) | [Source](papers/08-thorp-cycle-universality/thorp-cycle-universality.tex) |

The PDFs are committed deterministic snapshots compiled from the linked sources. CI rebuilds every document from a clean checkout and requires the rebuilt PDF to be byte-for-byte identical to the committed snapshot. Intermediate files are kept out of the repository.

## Theorem map

The summaries for Papers I--IV describe the preserved local versions. The dedicated Luce/Tsetlin repository is authoritative for their current organization, review status, and later total-cycle results.

### I. Luce/Tsetlin boundary, microscopic, endpoint, and macroscopic laws

The stationary distribution of the Tsetlin library is the Luce distribution, equivalently the ranking induced by independent exponential clocks. The comprehensive manuscript develops four complementary regimes.

For uniformly positive continuous profiles it proves joint Poisson limits for every fixed cycle-count vector and an exponentially small correction to the uniform trace law:

$$
\lambda_r=\frac1r+O_f\left(\frac{q^r}{r}\right),\qquad 0 < q < 1.
$$

Under uniformly comparable positive weights, the ranked macroscopic cycle lengths converge to $\mathrm{PD}(1)$ and the size-biased deletion order converges to $\mathrm{GEM}(1)$.

For the Sukhatme profile and more general endpoint-regular profiles, the manuscript proves logarithmic fixed-point means, local terminal Poisson point processes, a global Poisson approximation for the fixed-point count, fixed-length endpoint-cycle asymptotics, and microscopic and mesoscopic endpoint limits. It also contains the exact top-window comparison identities and the bottom-window leakage theorem.

The manuscript's original open-problem section predates Paper II below; the mesoscopic conjecture recorded there is superseded by the later switching paper.

### II. Mesoscopic Luce cycles

For rates with a uniformly bounded largest-to-smallest ratio, Paper II proves

$$
\mathbb{E}C_{n,r_n}\sim\frac1{r_n}
\qquad
\text{whenever }r_n\to\infty\text{ and }r_n=o(n),
$$

and, for every $a_n\to\infty$ with $a_n=o(n)$, convergence of the rescaled cycle-length point process to the scale-invariant Poisson point process with intensity

$$
\frac{\mathrm{d}x}{x}.
$$

The final free-depth version proves its short-root estimate internally and does not import the macroscopic $\mathrm{PD}(1)$ or $\mathrm{GEM}(1)$ theorem. Its endpoint-mixing theorem is fixed-dimensional and annealed relative to a coarse clock environment; it does not claim a fully quenched arbitrary-deletion local law.

### III. Erdős--Turán universality for comparable-rate Luce permutations

For arbitrary comparable-rate triangular arrays, with no limiting profile assumption,

$$
\frac{\log\mathrm{ord}(\sigma_n)-\frac12(\log n)^2}
{\sqrt{\frac13(\log n)^3}}
\Rightarrow N(0,1).
$$

The proof combines the switching theory with an arithmetic product-to-least-common-multiple comparison.

### IV. Sharp normal approximation and first Edgeworth term

Writing $O_n=\mathrm{ord}(\sigma_n)$, $m_n=\mathbb{E}\log O_n$, and $L=\log n$, the quantitative supplement proves

$$
\mathrm{d}_{\mathrm K}\left(
\frac{\log O_n-m_n}{\sqrt{L^3/3}},N(0,1)
\right)
\le \frac{C_\kappa}{\sqrt L},
$$

and, uniformly in $x$,

$$
\mathbb{P}\left(
\frac{\log O_n-m_n}{\sqrt{L^3/3}}\le x
\right)
= \Phi(x)-\frac{\sqrt3}{8}(x^2-1)\varphi(x)L^{-1/2}
+o_\kappa(L^{-1/2}).
$$

Thus the $L^{-1/2}$ Kolmogorov order is optimal. The theorem uses the exact mean at this precision; an explicit deterministic center accurate to $o(L)$ is a separate problem.

### V. One-shuffle universality: riffle and shelf shuffles

Paper V couples the **exact integer order** after one shuffle to the order of a uniform permutation of the same size. The probability that the two truncated orders disagree at any cutoff from $m$ to $n$ is at most $C e^{-c\\sqrt{\\log m}}$. This applies to biased riffles and standardized words with largest atom bounded away from one, the stated major-index models, arbitrary asymmetry with at least two shelves, and interior asymmetry bounded away from both endpoints with one shelf.

With $L=\\log n$, the canonical paper gives the full first Edgeworth expansion using a deterministic prime-power sum through $L^2$. The elementary center $L^2/2-L\\log L+L$ preserves the same first correction with an unconditional remainder $o(L^{-1/2})$. The joint functional count/order theorem and exact-mean expansion hold across the same models. For ordinary prime-power riffles, the endpoint correction already follows by identifying the order with a random polynomial's splitting-field degree. The corrected quantitative working text preserves its earlier endpoint argument. [Proof and overlap audit](notes/shuffle-audit-2026-12-01.md).

### VI. Radial LRU extremality and move-to-front tails

[arXiv:2605.26107](https://arxiv.org/abs/2605.26107) proves that, for every nontrivial cache capacity, uniform popularity is the unique global minimizer of the exact stationary LRU hit rate. More sharply, every nonconstant straight-line ray away from the uniform popularity vector strictly increases the hit rate. In move-to-front language, the entire stationary search-cost distribution improves strictly in the usual stochastic order along such rays.

The May arXiv version gives both a positive pair-square formula for the radial derivative and an occupancy-Jacobian proof. The revision of 1 December 2026 adds a sharp quadratic lower bound and an identity for ordered logarithmic growth along general paths. In particular, the hit rate strictly increases as fixed, unequal positive weights are raised to a common nonnegative power and renormalized. All nontrivial move-to-front search-cost tails strictly decrease along these families. Taking $a_i=1/i$ proves the finite-catalogue Zipf miss-rate monotonicity conjecture in Makowski and Vanichpun (2005), Section 13.2, Conjecture 1.20 in the author manuscript. These extensions were added in December; they are not attributed to the May posting. Full Schur-concavity under arbitrary majorization remains false.

### VII. Residual-mass transform order

For the size-biased prefix $S_C(p)$, put $Q_C(p)=1-p(S_C(p))$. This sequel strengthens the radial conclusion of Paper VI from the mean hit rate to a transform order for the full residual miss mass, and connects that same random variable to coupon-collector discovery time:

$$
\mathrm{MR}_{\mathrm{LRU}}(C;p)=\mathbb{E}Q_C(p),
\qquad
\mathbb{E}_p[T_{C+1}-T_C]=\mathbb{E}Q_C(p)^{-1}.
$$

This paper is adjacent to the permutation-cycle program but uses the same Plackett--Luce/Gumbel size-biased ordering mechanism.

### VIII. Cycle universality for one physical Thorp shuffle

Paper VIII studies one random binary feedback-shift-register permutation, with the feedback function sampled **once and reused**. It obtains uniform joint cycle factorial-moment estimates for every fixed number of cycles, allowing arbitrary ratios of their lengths when their total length is below any fixed exponent less than two thirds of the dyadic state-space size. The two-sided estimate assumes each prescribed length is at least four times the register width.

The consequences include a truncated functional Erdős--Turán Gaussian law, independent Poisson limits on sets of bounded harmonic mass, a scale-invariant Poisson cycle process, a Dickman law for truncated cycle mass, and the uniform limit for the largest cycle below a cutoff. The count vector from twice the register width through a sub-birthday cutoff admits a quantitative Poisson approximation. Separated mesoscopic cutoffs yield independent limiting Dickman-mass and largest-cycle pairs. Exact short-cycle binomial laws and lower bounds for the full order and cycle count are also recorded.

Paper VIII answers a question implicit in Stark's short-cycle paper. For a primitive word of length $k$, the prefix of length $2k-2$ of its periodic repetition has least period $k$. For every $k$ at least three the assertion can fail at length $2k-3$. This application of the Fine–Wilf theorem is separate from the Golomb–Welch–Goldstein cycle comparison, for which the paper proves a mesoscopic count law and a one-sided bound on the full count.

The published v2 revision proves the full scalar Erdős–Turán law for the order and the scalar central limit theorem for the total cycle count. Section 12 combines the two-path editing theorem with oriented feedback switches. Unconditional uniform cycle moments at the two-thirds endpoint and a full initial-vector Poisson approximation above the birthday range remain open. [Full-order proof audit](notes/thorp-full-order-audit.md). Paper VIII is an authored single-permutation cycle-statistics paper; the external OpenAI paper below studies mixing after multiple independent physical shuffles. [Scope, finite checks, and validation](papers/08-thorp-cycle-universality/README.md).

## Working branches

| Document | Status | PDF | LaTeX |
| --- | --- | --- | --- | --- |
| Functional Erdős--Turán Universality for Comparable-Rate Luce Permutations | Preserved historical working snapshot; [current manuscript](https://github.com/long-mathematics/luce-tsetlin-permutations/blob/main/papers/functional-erdos-turan/functional-luce-erdos-turan.tex) migrated | [Read PDF](output/pdf/functional-luce-erdos-turan.pdf) | [Source](notes/working/functional-luce-erdos-turan.tex) |
| Erdős--Turán, Berry--Esseen, and Edgeworth Universality after One Shuffle | Superseded quantitative draft, incorporated into Paper V | [Read PDF](output/pdf/one-shuffle-edgeworth-optimality.pdf) | [Source](notes/working/one-shuffle-edgeworth-optimality.tex) |

Paper V is the canonical source for the one-shuffle Edgeworth result. The functional Luce file is retained unchanged for provenance and is not the canonical editing copy.

## Mesoscopic total-cycle branch: audit status

A July candidate attempted to resolve both the mesoscopic cycle process and the total number of cycles. An adversarial audit found structural defects in that version, including the slab good event, adaptive-history treatment, and the factorial-moment-to-CLT step. The verdict on that candidate remains unchanged: this repository does **not** promote its total-cycle expectation/CLT claim to the established theorem list.

A later functional manuscript uses a different Campbell--Stein and growing-dimensional product-Poisson argument rather than the rejected candidate's factorial-moment route. Following a scoped audit and integration, the dedicated Luce/Tsetlin repository records the resulting functional total-cycle CLT and a separate quantitative manuscript on exact-mean Poisson approximation, sharp Berry--Esseen bounds, and lattice Edgeworth expansions. Those newer proofs do not reinstate the candidate's proposed sampled-profile expectation expansion. See the [current theorem-status register](https://github.com/long-mathematics/luce-tsetlin-permutations/blob/main/THEOREM_STATUS.md) for the precise claims and review boundaries.

The rejected historical sources remain preserved for provenance:

- [resolution candidate](notes/provenance/mesoscopic-total-cycle-resolution-candidate.tex)
- [audit and repair note](notes/provenance/mesoscopic-audit-and-repair.tex)
- [free-depth endpoint audit](notes/provenance/free-depth-endpoint-audit.md)

See [repository status](notes/repository-status.md) for the local provenance and migration boundary.

## Thorp shuffle

The optimal-order Thorp mixing theorem below is an **external OpenAI result**, not a Long-authored manuscript. The distinct Long-authored one-physical-shuffle cycle theorem is Paper VIII above. A pinned copy of its LaTeX source is kept under `third_party/openai-thorp/` with the original Apache-2.0 license and provenance.

For $n=2^d$, its main theorem states

$$
\left\\|q_d^{*(1600d)}-U_{2^d}\right\\|_{\mathrm{TV}}\longrightarrow0,
\qquad
t_{\mathrm{mix}}(d)=\Theta(d).
$$

- [Read PDF](output/pdf/openai-thorp-mixing.pdf)
- [Source](third_party/openai-thorp/main.tex)
- [Conditional-flow source](third_party/openai-thorp/conditional-flow.tex)
- [References source](third_party/openai-thorp/references.tex)
- [Provenance and attribution](third_party/openai-thorp/README.md)
- [Apache-2.0 license](third_party/openai-thorp/LICENSE)

The repository also contains an [exact finite audit program](scripts/thorp_moment_audit.cpp) for a rooted cyclic-word factorial-moment identity associated with one physical Thorp shuffle. It verifies 156 identities for dimensions $d=2,3,4,5$ using exact integer arithmetic. These finite checks do not prove the asymptotic mixing theorem.

## Build and verification

On Debian/Ubuntu:

```sh
sudo apt-get install latexmk texlive-latex-extra texlive-fonts-recommended texlive-science lmodern poppler-utils python3 g++ make
```

From the repository root:

```sh
make pdf     # compile the eight papers, two working notes, and the pinned external Thorp paper
make check   # verify hashes, rebuild PDFs byte-for-byte, and check README links/math syntax
make test    # repository unit tests
make verify  # run exact LRU, residual-mass, Thorp, and Paper VIII checks
```

All canonical LaTeX sources are standalone except the pinned Thorp source, which includes its companion file. PDFs are committed under `output/pdf/`; intermediates stay in `.build/`. The [manifest](output/pdf/manifest.json) records source hashes, PDF hashes, and page counts.

The README intentionally uses GitHub's dollar-delimited inline math and double-dollar display blocks. It defines no custom LaTeX macros. The repository linter uses an explicit allowlist for the TeX commands appearing here, so manuscript-only or unsupported commands cannot silently break GitHub rendering.

## Scripts

| Script | Purpose |
| --- | --- |
| [Build and snapshot checker](scripts/build.py) | Compile manuscripts, refresh the PDF manifest, verify deterministic PDF bytes and hashes, and lint README links and math syntax |
| [LRU growth identity](scripts/check_lru_growth_order.py) | Exact rational checks of the path-derivative identity and quadratic bound over six finite profiles |
| [Residual-mass order](scripts/check_residual_mass_order.py) | Exact finite checks of the scalar and joint order conclusions and boundary counterexamples |
| [Thorp exact finite audit](scripts/thorp_moment_audit.cpp) | Exact integer check of 156 rooted cyclic-word factorial-moment identities in dimensions $d=2,3,4,5$ |
| [Paper VIII reproducibility](scripts/thorp-cycle-universality/reproduce.py) | Re-run preserved multiscale finite checks and the additions audit; optionally rebuild Paper VIII and compare deterministic snapshots |

The repository tests are in [`tests/test_repository.py`](tests/test_repository.py).

## Repository layout

```text
papers/                     eight local manuscripts; Luce Papers I--IV are preserved snapshots
notes/working/              superseded quantitative one-shuffle draft and preserved Luce snapshot
notes/provenance/           historical candidates and audits
third_party/openai-thorp/   pinned external source and license
scripts/                    build checks and finite computations
output/pdf/                 committed PDF snapshots and manifest
tests/                      repository regression tests
```

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Mathematical changes should be separated from editorial/build changes. Changes to the migrated Luce/Tsetlin series belong in the [dedicated repository](https://github.com/long-mathematics/luce-tsetlin-permutations); the preserved Luce files here should not be edited independently. Do not infer proof status from a filename or chronology alone; update the appropriate status note when a theorem is promoted, weakened, or withdrawn.

## License

Repository-authored code and documentation are available under the [MIT License](LICENSE). Individual manuscript copyright remains with the author. The pinned OpenAI Thorp source is redistributed under its [Apache-2.0 license](third_party/openai-thorp/LICENSE).

[October 2026 research sources and verification code](research/2026-10/README.md).
