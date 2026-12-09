# Sparse boards and conditioned cycles

The October working notes treat two questions about a uniform random permutation.

- [Sparse permutation boards](sparse-boards.md) records a finite counterexample, the rook identity, and a proposed asymptotic argument. The uniform cutoff estimate for large row and column degrees remains open in this draft.
- [Conditioned cycle lengths](conditioned-cycles.md) gives exact multiplicity and factorial-moment formulas. Its limit arguments rely on local estimates for conditioning on a prescribed cycle count.

Run `python3 verify.py` in this directory to enumerate every three-by-three board, check the two counterexample probabilities, and verify the conditional cycle identities by listing permutations through order eight.
