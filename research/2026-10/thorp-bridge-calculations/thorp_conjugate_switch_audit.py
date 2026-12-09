"""Exact checks for the conjugate-switch proposal (Python standard library only).

Checks the corrected marked identity for every atom of the feedback law in
widths 3 and 4, compares the uncorrected scalar identity, tests the primitive
pair-product factorization, and checks terminal-reuse bounds. Finite checks
supplement, rather than prove, the mathematical arguments.
"""
from __future__ import annotations
from collections import Counter
from fractions import Fraction
from itertools import product
import json
from pathlib import Path


def permutation(d: int, f: int) -> list[int]:
    half = 1 << (d-1)
    return [((x & (half-1)) << 1) | ((x >> (d-1)) ^ ((f >> (x & (half-1))) & 1))
            for x in range(2*half)]


def cycles(p: list[int]) -> list[list[int]]:
    seen = set()
    out = []
    for x in range(len(p)):
        if x in seen:
            continue
        c, y = [], x
        while y not in seen:
            seen.add(y)
            c.append(y)
            y = p[y]
        out.append(c)
    return out


def switching_checks(d: int) -> dict:
    N, half = 1 << d, 1 << (d-1)
    nf = 1 << half
    ps = [permutation(d,f) for f in range(nf)]
    lens, unpaired = [], []
    lhs, raw, corrected = [0]*(N+1), [0]*(N+1), [0]*(N+1)
    for p in ps:
        lengths, U = [0]*N, [0]*(N+1)
        for c in cycles(p):
            r, S = len(c), set(c)
            U[r] += sum((x ^ half) not in S for x in c)
            for x in c:
                lengths[x] = r
        lens.append(lengths)
        unpaired.append(U)
        for r in range(1,N+1):
            lhs[r] += U[r]
        for x in range(N):
            y = x
            for r in range(1,N+1):
                y = p[y]
                if y == (x ^ half):
                    raw[r] += 1
                    corrected[r] += int(lengths[x] > r)
    assert lhs == corrected
    for f in range(nf):
        rhs = [0]*(N+1)
        for x in range(N):
            g = f ^ (1 << (x & (half-1)))
            y = x
            for r in range(1,lens[g][x]):
                y = ps[g][y]
                rhs[r] += int(y == (x ^ half))
        assert rhs == unpaired[f]
    # Conditional on all other bits, the conjugate pair changes connectivity.
    half_checks = 0
    for u in range(half):
        for f in range(nf):
            if (f >> u) & 1:
                continue
            flags = []
            for g in (f, f ^ (1 << u)):
                c = next(c for c in cycles(ps[g]) if u in c)
                flags.append(int(u + half in c))
            assert sum(flags) == 1
            half_checks += 1
    return dict(d=d, feedback_functions=nf,
        marked_integer_coefficients_checked=nf*N,
        conditional_half_checks=half_checks,
        uncorrected_mismatches=[dict(r=r,lhs=str(Fraction(lhs[r],nf)),
                                    rhs=str(Fraction(raw[r],nf)))
                               for r in range(1,N+1) if lhs[r] != raw[r]])


def primitive(b: tuple[int,...]) -> bool:
    r = len(b)
    return not any(r % k == 0 and all(b[i] == b[i % k] for i in range(r))
                   for k in range(1,r))


def cyclic_product(b: tuple[int,...], d: int) -> tuple[int,int]:
    r = len(b)
    W = [tuple(b[(i+j)%r] for j in range(d)) for i in range(r)]
    V = [tuple(b[(i+j)%r] for j in range(1,d)) for i in range(r)]
    F = 1
    for j in range(r):
        for i in range(j):
            if V[i] == V[j] and b[i] != b[j]:
                F *= 2 if b[(i+d)%r] != b[(j+d)%r] else 0
    expected = 1 << (r-len(set(V))) if len(set(W)) == r else 0
    return F, expected


def open_pair_product(b: tuple[int,...], d: int) -> int:
    F = 1
    for j in range(len(b)-d):
        for i in range(j):
            if b[i+1:i+d] == b[j+1:j+d] and b[i] != b[j]:
                F *= 2 if b[i+d] != b[j+d] else 0
    return F


def likelihood(b: tuple[int,...], d: int) -> int:
    """True open-path density relative to iid bits; includes repeated states."""
    known, M = {}, 1
    for i in range(len(b)-d):
        u, z = b[i+1:i+d], b[i] ^ b[i+d]
        if u in known:
            M *= 2 if known[u] == z else 0
        else:
            known[u] = z
    return M


def word_checks() -> dict:
    nfactor = 0
    for d in (2,3,4):
        for r in range(1,13):
            for b in product((0,1), repeat=r):
                if primitive(b):
                    a,c = cyclic_product(b,d)
                    assert a == c
                    nfactor += 1
    nmart = 0
    for d in (2,3,4):
        for n in range(d,13):
            for b in product((0,1),repeat=n):
                assert 2*likelihood(b,d) == likelihood(b+(0,),d)+likelihood(b+(1,),d)
                nmart += 1
    b = (0,0,0,1,0)
    raw = [open_pair_product(b,2),open_pair_product(b+(0,),2),open_pair_product(b+(1,),2)]
    assert raw == [1,0,0]
    return dict(primitive_factorizations_checked=nfactor,
                true_density_martingale_checks=nmart,
                raw_pair_product_counterexample=dict(d=2,prefix='00010',
                    current=raw[0],next_zero=raw[1],next_one=raw[2]))


def terminal_checks(d: int) -> dict:
    N, half = 1 << d, 1 << (d-1)
    nf = 1 << half
    Q, S, bad, surviving_bad = ([0]*(N+1) for _ in range(4))
    for f in range(nf):
        p = permutation(d,f)
        ls = [0]*N
        for c in cycles(p):
            Q[len(c)] += len(c)
            for x in c:
                ls[x] = len(c)
        for x in range(N):
            path = [x]
            for _ in range(N):
                path.append(p[path[-1]])
            for h in range(1,ls[x]):
                S[h] += int(path[h] == (x ^ half))
            for r in range(d,N):
                ctx = [v & (half-1) for v in path[:r]]
                R = any(ctx[i] in ctx[:i] for i in range(r-d,r))
                bad[r] += R
                surviving_bad[r] += R and ls[x] > r
    for r in range(d,N):
        assert surviving_bad[r] <= d*sum(S[1:r])
        assert bad[r] <= (d+1)*sum(Q[1:r+1])
    return dict(d=d, function_root_pairs=nf*N,
                integer_inequalities_checked=2*(N-d))


def main() -> None:
    result = dict(switching=[switching_checks(d) for d in (3,4)],
                  words=word_checks(),terminal_reuse=[terminal_checks(d) for d in (3,4)])
    text = json.dumps(result, indent=2)
    target = Path(__file__).with_name('thorp_conjugate_switch_audit_results.json')
    target.write_text(text+'\n',encoding='utf-8')
    print(text)

if __name__ == '__main__':
    main()
