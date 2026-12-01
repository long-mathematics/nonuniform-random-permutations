# Audit and repository reconciliation, 30 November 2026

This ongoing internal review covers the four active papers and the one active quantitative working branch in this repository, alongside the sixteen active manuscripts in the [canonical Luce/Tsetlin repository](https://github.com/long-mathematics/luce-tsetlin-permutations). It is not independent refereeing, formal verification, or a completed novelty audit. No submission is made or recorded merely because a paper compiles.

## Reconciliation with the Luce/Tsetlin repository

The starting revision here is `87de88f`; the Luce/Tsetlin starting revision is `24be08fabda1ceb6c8d27ac70afe611644c7ec63`. Comparing this repository with the migration baseline `6178a99a8f2ee7b6416edd026e7780b9b8fa9fa0` shows only README and status-note changes. All five local Luce sources (Papers I–IV and the functional working snapshot) remain byte-for-byte identical to that baseline and to their frozen copies under `archive/6178a99/` in the canonical repository. There are no post-migration manuscript fixes here to transfer back. The historical sources remain unchanged.

The extra active subjects are not duplicate Luce extraction targets:

| Source | Review status | Release status |
| --- | --- | --- |
| Paper V, one-shuffle universality | [Integrated audit](shuffle-audit-2026-12-01.md), tightness proof corrected, integer order path theorem added, prime-power overlap credited | Recommended for submission |
| One-shuffle Edgeworth working branch | Quantitative results integrated into Paper V; earlier endpoint proof retained, functional proof corrected | Superseded, no separate submission |
| Paper VI, radial LRU extremality | Both original proofs read; ordered-growth identity, power-family/Zipf theorem, and sharp quadratic bound added and checked; references updated | arXiv:2605.26107v1 contains the original radial results; December revision submitted as [2612.00064v1](https://hexagonmath.org/abs/2612.00064v1) (published) |
| Paper VII, residual-mass transform order | Full proof reviewed; scaling proof repaired and joint vector theorem added; references checked and companion scope reconciled | Submitted as [2612.00065v1](https://hexagonmath.org/abs/2612.00065v1) (published) |
| Paper VIII, single-Thorp cycle universality | [Proof and overlap audit](shuffle-audit-2026-12-01.md), separated-scale limits and sharp answer to Stark’s period observation added | Recommended for submission |

The pinned third-party OpenAI Thorp mixing manuscript is not a Long-authored submission candidate and is not an input to the single-shuffle theorem. The one-physical-shuffle, independently repeated mixing, and register-feedback models must remain distinguished.

## LRU proof review and December extensions

The entire radial LRU manuscript, including the positive pair-kernel and occupancy-Jacobian proofs, was checked against its May arXiv version. Both proofs were present in that public version. The residue coefficients, integral positivity, occupancy sensitivities, occupancy ordering, strictness, and search-cost-tail consequences were checked. The new path identity expresses the derivative as a sum of pairwise logarithmic-growth differences multiplied by ordered occupancy differences and a positive sensitivity kernel. It proves strict hit-rate improvement for every nonconstant normalized power family with nonnegative exponent. The corresponding Zipf specialization proves the conjecture stated in Makowski and Vanichpun's 2005 author manuscript, Section 13.2, Conjecture 1.20; their Theorem 1.19 supplies a large-exponent asymptotic. The separate output-popularity conjecture in Section 14.2 is not resolved here. The paper also gives a sufficient comparison between nonuniform starting points and a sharp quadratic lower bound on the hit-rate gap. It does not restore full Schur-concavity.

The author manuscript is available from [the University of Maryland repository](https://api.drum.lib.umd.edu/server/api/core/bitstreams/64badcb5-ca04-4423-9542-8efb75dadb52/content), and the [publisher record](https://doi.org/10.1007/0-387-25551-6_13) confirms the 2005 chapter, pages 333–365. The December extensions are explicitly dated separately from the 25 May arXiv posting. Searches did not identify a prior proof of that Zipf conjecture; this is not an exhaustive priority certification. No novelty claim is made for the quadratic bound alone.

The 2026 paper [Stochastic Caching via Subset Entropy](https://doi.org/10.4230/LIPIcs.APPROX-RANDOM.2026.2) is cited and compared: its entropy-dependent competitive bounds against offline optimal caching concern a different question from exact finite-catalogue stationary monotonicity. The older caching, move-to-front, majorization, and exact-formula references were checked against primary publisher or author records; King's contribution appeared in the 1972 proceedings volume of the 1971 congress. The exact finite program checks 64 derivative identities and quadratic bounds over six profiles of sizes two through six, including ties, uniform weights, and unordered directions. These computations are supplementary to the general proof.

## Residual-mass transform-order proof review

The exponential/Gumbel representation, size-biased prefix law, LRU no-miss identities, geometric/exponential discovery increments, one-way crossings, strict positive-probability boundary crossings, scalar increasing-convex order, cost consequences, and limiting-scope counterexamples were read in full. No fatal gap was found in the scalar result.

The old hinge proof of the scaling lemma omitted the positive atom at the threshold from its right derivative and asserted an unnecessarily restrictive finite curvature-measure representation. It is replaced by convexity and Jensen: for `g(a)=E phi(c+aX)`, `E X>=0` implies `g(a)>=g(0)`, so convexity makes `g` nondecreasing for `a>=0`. The lemma now explicitly includes `c` in its interval. The residual-cost corollary explains the positive lower bound on residual mass before applying costs singular at zero.

The same proof works for a vector: all prefix h-masses are coordinatewise nondecreasing under one common Gumbel coupling and have nonnegative means. The new `thm:joint-icx` proves multivariate increasing-convex order for `(M_1,...,M_{N-1})` and strict joint Laplace-transform monotonicity for `(Q_1,...,Q_{N-1})`. Joint convexity, rather than separate coordinate convexity, is essential. It does not prove usual stochastic order of the residual vector or joint discovery increments; products of marginal survival functions are not generally jointly convex. The open-question section is revised accordingly.

## Existing publication check

The official [arXiv record](https://arxiv.org/abs/2605.26107) identifies Christopher D. Long's radial LRU paper, first submitted 25 May 2026, with v1 the only version displayed. The [author search](https://arxiv.org/search/math?query=Long%2C+C+D&searchtype=author) returned seventeen records; only this title matches the present collection. The search also returns a different author's older paper, so name initials alone are not an identity match. The sibling coupon-collector manuscripts are related work, not versions of the residual-mass paper.

The authenticated Hexagon account's complete nine-entry submission list was inspected read-only on 1 December UTC (30 November local). None matches the sixteen Luce manuscripts or the five active documents here. This includes both published and pending entries; no private submission was created during the check. Public keyword searches are supplementary and are not treated as proof of absence under every title or contributor.

Before deposit, check again for a matching existing record or in-flight submission. Distinguish a new Hexagon deposit of an arXiv paper from a replacement version of an existing Hexagon record. Contributor declarations and licensing are not inferred from the review.

The repeat check on 1 December inspected the complete eleven-entry authenticated account list and public author/subject results. It found no prior deposit of either the radial LRU or residual-mass paper. The new mesoscopic submission and regular-profile private draft were identified as this audit's own records. Six Luce papers have since been submitted and are recorded in the canonical repository; their pending status does not concern Papers VI or VII here.

Hexagon's [official policy](https://hexagonmath.org/about), checked at the author's request, explicitly permits the same work to be posted to Hexagon and arXiv. Existing arXiv publication is therefore not a submission hold. Use the arXiv identifier field and verify authority to grant the selected license; [arXiv's licensing guidance](https://info.arxiv.org/help/license/index.html) says ordinary posting leaves copyright with its holder.

## Reference and build corrections

Anceaume–Busnel–Schulte-Geers–Sericola's [Theorem 1](https://arxiv.org/pdf/1504.03878) gives stochastic monotonicity of partial collection times under pairwise averaging, not just uniform minimization. The residual-mass introduction and future-directions paragraph now acknowledge that full marginal result. Their theorem does not give ordered differences of collection times by subtraction. Hildebrand's [publisher record](https://doi.org/10.1017/S0269964899133084) confirms the 1999 counterexample to full Fill–Holst Schur-concavity. These are distinct from the radial conclusions.

The original build embedded the physical output directory in PDF trailer identifiers. This caused unchanged manuscripts to fail byte checks in other checkouts. The canonical Luce repository already fixes this with a stable CI identifier namespace. That fix is now reconciled here, preserving source-level trailer choices and the original CI snapshot identifiers. An actual two-directory TeX regression check covers both generated and source-owned identifiers. No frozen manuscript source or historical PDF is intentionally changed by this repair.

## Chronology and release judgment

The 1 December residual-mass revision pins the original radial comparison to arXiv v1 and separately cites the companion's new ordered-growth theorem at commit `058c24cce1d03ce3dd22dd88b32e6951ce260e30`. It removes the claim that positive derivative terms occur only along radial directions. The new power-family mean-hit result is not claimed as a consequence of the radial residual transform theorem. King's proceedings year is corrected to 1972, and verified DOI/version links are added for the 2015 coupon-collector and 2004 locality papers. All sixteen bibliography entries, including the two distinct companion versions, have been checked against publisher, author, or pinned repository sources.

The author reports development months before the newly found related literature. Preserve that history while distinguishing author-reported development, manuscript dates, Git timestamps, and verified public postings. The May arXiv LRU posting is direct public chronology evidence. The residual-mass source is dated June 2026; that manuscript date alone is not proof of a June public deposit.

Overlap does not automatically prevent release. Assess independent methodology, exact hypotheses, quantitative conclusions, and useful extensions. Conversely, compilation, finite numerical checks, or a historical favorable audit do not make an incomplete argument ready for submission.

## Validation of this batch

All 14 repository tests and all 11 deterministic PDF checks pass in the matching Ubuntu 24.04 environment. The only changed PDF is the revised residual-mass manuscript; all fifteen pages were visually inspected, with enlarged inspection of the scaling lemma and joint theorem. The other ten PDFs retain their original bytes. The exact residual-mass enumeration passes 476 order comparisons over six profiles and both boundary counterexamples. The existing Thorp checks also pass (156 exact moment identities and reproduction of the frozen audit suites). These finite computations supplement the proofs; they do not establish the general theorems. Current source/PDF hashes are in `output/pdf/manifest.json`; remote CI remains to be checked for the committed PR head.

For the subsequent LRU extension, the fourteen tests and eleven deterministic PDF checks also pass; all fifteen LRU pages were visually inspected, including enlarged inspection of the new bound, identity, and power-family result. The 64 exact derivative checks pass. The final companion-reference revision passes the same fourteen tests and eleven deterministic checks; all sixteen pages were visually inspected. The full finite verification target also passes, including the 476 residual comparisons and existing Thorp suites.

## Caching-paper submission receipts, 1 December

After explicit private-upload and separate final approvals, the revised radial LRU and residual-mass manuscripts were submitted as `2612.00064v1` at 05:10:27 UTC and `2612.00065v1` at 05:10:37 UTC. The exact source commit is `ba275573278b756a8011526d1625a8168b38131c`. Public-safe receipts in `submissions/` record the source files, ZIP/bundle/tree hashes, and license. Both prechecks were warning-free, source and metadata were reconciled, and all 31 server-preview pages were visually inspected. The LRU PDF's sole text-extraction difference was superscript ordering in one page-4 formula; enlarged local/server renders agree. The source files were unchanged after review. The source-bound submissions have since appeared on Hexagon.

## Public release on 1 December 2026

- Radial Extremality for LRU Caching and the Fill–Holst Conjecture appeared at 2026-12-01 06:16:00 UTC. [2612.00064v1](https://hexagonmath.org/abs/2612.00064v1)
- Residual-Mass Transform Order for LRU Caching and the Coupon Collector appeared at 2026-12-01 06:16:27 UTC. [2612.00065v1](https://hexagonmath.org/abs/2612.00065v1)
