# Cycle Universality for a Single Thorp Shuffle

**Author:** Christopher D. Long  
**Revision:** Published as [Hexagon 2612.00084v2](https://hexagonmath.org/abs/2612.00084v2). [Version 2 receipt](../../submissions/thorp-cycle-universality-2612.00084v2.json).

**Manuscript date:** 1 December 2026

[Read the paper](../../output/pdf/thorp-cycle-universality.pdf) · [LaTeX source](thorp-cycle-universality.tex)

## Results and scope

The manuscript studies one physical Thorp shuffle on a dyadic state space, equivalently a uniformly random binary noncoalescing feedback shift register. The feedback function is sampled once and reused.

For every fixed number of cycles, it proves uniform joint factorial-moment asymptotics at all length ratios, provided the total length is below a fixed exponent less than two thirds of the state-space size and each component in the two-sided estimate is at least four times the register width. It derives the truncated functional Erdős–Turán law, Poisson approximation on sets of bounded harmonic mass, a scale-invariant Poisson process, Dickman truncated mass, and a uniform limit for the largest cycle below the cutoff.

At separated moving cutoffs the Dickman-mass and maximum pairs are asymptotically independent across scales. A separate quantitative theorem approximates all counts from twice the register width through a sub-birthday cutoff. The appendix records exact short-cycle binomial laws and an elementary joint-independence range. Fine–Wilf answers Stark’s period observation with sharp length $2k-2$. The truncated count and a one-sided lower bound address the mesoscopic part of the Golomb–Welch–Goldstein comparison. Lower bounds are also given for the full order.

Section 12 of the published revision proves the full scalar Erdős–Turán law and the Gaussian limit for the total cycle count. Its near-linear moment comparison is conditional on a common high-probability table event. Unconditional uniform factorial moments at the two-thirds endpoint, unrestricted growing-order moments, and full-initial-vector Poisson approximation above the birthday scale remain open. [Published Hexagon v1](https://hexagonmath.org/2612.00084v1) · [Post-v1 proof audit](../../notes/thorp-full-order-audit.md).

## Relationship to other material

This is a Christopher D. Long manuscript, maintained as Paper VIII. It is separate from the externally authored OpenAI mixing paper in `third_party/openai-thorp/`. No independent-round mixing theorem or macroscopic Poisson–Dirichlet theorem is used as an input to its proofs. Paper V in this repository supplies related one-shuffle context, not an unproved dependency.

## Build and checks

The LaTeX source is standalone and includes its bibliography. After registering it in the repository build list, the normal `make pdf` and `make check` commands apply.

The supplementary checks can also be run from the repository root:

```sh
python3 scripts/thorp-cycle-universality/reproduce.py
python3 scripts/thorp-cycle-universality/audit_full_order.py
```

The first command replays the preserved finite audits and checks a deterministic rebuild of this manuscript. The second checks the full-order proof’s coin-window probabilities, shared-table editing, dyadic counting bound, and oriented switching identities. Exact PDF byte identity requires the same pdfTeX toolchain as the pinned CI runner; another pdfTeX release may generate a text-equivalent PDF with different bytes. It requires Python 3, a C++17 compiler, `latexmk`, and the repository's TeX dependencies. No shell escape is needed.

[Revision history](../../notes/provenance/thorp-cycle-universality/CHANGELOG.md) · [Review and validation record](../../notes/provenance/thorp-cycle-universality/REVIEW-AND-VALIDATION.md)

The computations check finite identities and reproducibility. They are not substitutes for the analytic proofs, independent peer review, formal verification, or a comprehensive novelty review. The author's manuscript copyright is retained.
