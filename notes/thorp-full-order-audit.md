# Audit of the full one-shuffle order theorem

The post-v1 manuscript adds the scalar order theorem and its immediate total-count corollary to Paper VIII. This is a second-pass AI proof audit. It treats the published two-segment editing theorem and Paper VIII's original moment theorem at exponent $5/8$ as inputs. The source at the v1 submission commit matched the source distributed by Hexagon byte for byte. [Published v1](https://hexagonmath.org/2612.00084v1) · [Deposit receipt](../submissions/thorp-cycle-universality-2612.00084v1.json) · [Revised manuscript](../output/pdf/thorp-cycle-universality.pdf)

## Two-path coupling

The required result is Theorem 6(i)–(iv) in the journal article, numbered Theorem 5 in the arXiv text. At width $d$ and segment length $s=\lfloor d\sqrt N\rfloor$, the editing algorithm generates two independent uniform starting states and uses a common feedback table. The two independent coin blocks begin at positions zero and $m=d+s$. A conjugate contact at times $i,j$ uses the matching contexts starting at $i+1,m+j+1$, with distinct bits at $i,m+j$. This offset places the predecessor inside each block even at time zero. The cutting and leftmost-repeat conclusions apply simultaneously. Their exceptional probability is $O(d^6/\sqrt N)$. [Journal article, Section 3.9](https://doi.org/10.1017/S0963548323000020) · [Preprint](https://arxiv.org/abs/1903.09183)

The independent-coin indicators admit a dependency-neighborhood Poisson bound. Equal shifts and overlapping windows are incompatible. For different shifts, the two matchings form a forest and each of the $2d$ constraints removes one independent bit. The approximation is averaged over feedback and starts. To control a typical feedback table, the proof first uses the exact mean $s^2/N$ for every table, then applies total variation only to the capped count divided by that mean. This gives the small expected excess without an unbounded-test assumption.

## Long-cycle switching

For a cycle of length $r$, mark $u$ whose conjugate lies outside, and put $v=\bar u$. Swapping successors joins the cycles. Starting at $v$ in the new table reaches $u$ at distance exactly $r$ strictly before the new period. The inverse flips the bit at $v$. The revised proof writes the weighted counting identity with the typicality indicator on the reconstructed source table. Changing one feedback bit perturbs the capped statistic by at most $8s/N$. This justifies enlarging the target event before summing the reverse switches.

For a contact with proper distance $h$ in $[R,2R)$, the charge to a pair of starting states retains both time offsets $i,j$. These four data recover the oriented state and the unique proper distance, even when different offsets give the same ordered pair of starts. The normalized charge is therefore at most $2(R+2s)+ND(f)$. Above the cutoff $b=\lfloor N\exp(-d^{1/4})\rfloor$ this costs a constant per dyadic interval after the $1/h$ weight. The conclusion bounds the expectation on typical tables and suffices for the ordinary-law probability bound.

## Cycle moments and the order comparison

The upper bound starts with an unrestricted prefix measure of mass at most $1+O(d^{-\infty})$. Root averaging for each longer prescribed cycle is performed on the ordinary marked measure, where the table event is invariant under changing roots. The total length after crossing $N^{5/8}$ dominates the exceptional mass term $N^{3/5}$. For the lower bound, the two-bridge calculation first identifies the pushforward on successful histories with its ordinary rooted mass. Only then is the high-probability condition imposed on the starting table. The overwritten table differs at at most $2kd$ entries. The conditional moment comparison and prime-power product-to-LCM estimate finish the order proof. The same estimates with unit weights give the total-count corollary.

## Reproducible finite checks

Run `python3 scripts/thorp-cycle-universality/audit_full_order.py` or `make verify` from the repository root.

- Full ordered path-pair laws from sequential coin editing and from feedback-table enumeration agree for $(d,s)=(2,3),(3,4)$. Every single and joint coin-contact probability at these sizes also agrees with the overlap calculation.
- For every feedback table through $d=4$, the exact mean and the dyadic counting inequality hold before capping, for both short windows and windows longer than the entire deck.
- All 2,101,392 oriented table/state pairs for $d=2,3,4,5$ satisfy the forward and inverse distance and period identities.

These checks concern finite identities. The limiting assertion uses the analytic estimates in Section 12. Independent human review of the extension remains outstanding.
