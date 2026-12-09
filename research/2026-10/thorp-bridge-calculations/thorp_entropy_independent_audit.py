#!/usr/bin/env python3
"""Finite exact checks of the Thorp entropy/closing argument.

No floating-point entropy or hashed type identification is used. Entropy
inequalities are exponentiated to inequalities between positive integers.
These finite checks do not prove asymptotic Poisson approximation.
"""
from collections import Counter
from functools import lru_cache
from pathlib import Path
import json
import time


def bitword(x: int, n: int) -> tuple[int, ...]:
    return tuple((x >> i) & 1 for i in range(n))


def blocks(w: tuple[int, ...], h: int, offset: int = 0) -> tuple[int, ...]:
    if h == 0:
        return (0,) * len(w)
    n = len(w)
    out = []
    for i in range(n):
        z = 0
        for j in range(h):
            z = 2*z + w[(i+offset+j) % n]
        out.append(z)
    return tuple(out)


def power_product(counts) -> int:
    z = 1
    for c in counts:
        if c:
            z *= int(c) ** int(c)
    return z


def type_key(w, h):
    c = Counter(blocks(w, h))
    return tuple(c.get(i, 0) for i in range(1 << h))


def conditional_ratio(c):
    # 2^(n [H_h-H_{h-1}]) = numerator / denominator.
    pre = tuple(c[2*i] + c[2*i+1] for i in range(len(c)//2))
    return power_product(pre), power_product(c)


def brute_cycle_totals(d):
    n = 1 << d
    out = Counter()
    for f in range(1 << (n//2)):
        seen = set()
        for x in range(n):
            if x in seen:
                continue
            y, length = x, 0
            while y not in seen:
                seen.add(y)
                length += 1
                ctx = y & (n//2 - 1)
                y = (ctx << 1) | ((y >> (d-1)) ^ ((f >> ctx) & 1))
            out[length] += 1
    return out


def check_identity(d):
    totals = brute_cycle_totals(d)
    nf = 1 << ((1 << d)//2)
    checked = 0
    for r in range(1, (1 << d)+1):
        weighted = 0
        for x in range(1 << r):
            w = bitword(x, r)
            if len(set(blocks(w, d))) != r:
                continue
            m = r-len(set(blocks(w, d-1, 1)))
            weighted += 1 << m
        assert weighted*nf == totals[r]*r*(1 << r), (d, r)
        checked += 1
    return {"dimension": d, "lengths": checked, "feedback_functions": nf}


def check_all_types(max_n=12, max_h=6):
    groups_checked = 0
    words_counted = 0
    for n in range(1, max_n+1):
        for h in range(1, min(n, max_h)+1):
            groups = Counter(type_key(bitword(x, n), h) for x in range(1 << n))
            for c, number in groups.items():
                numerator, denominator = conditional_ratio(c)
                assert number*denominator <= n*numerator, (n, h, c)
                groups_checked += 1
            words_counted += 1 << n
    return {"max_length": max_n, "max_block_length": max_h,
            "exact_type_classes_checked": groups_checked,
            "word_block_length_configurations": words_counted}


def check_single_entropy(d, r):
    valid, inequalities, graded = 0, 0, 0
    for x in range(1 << r):
        w = bitword(x, r)
        if len(set(blocks(w, d))) != r:
            continue
        valid += 1
        ctx = blocks(w, d-1, 1)
        m = r-len(set(ctx))
        for h in range(1, d+1):
            c = type_key(w, h)
            assert power_product(c) >= (1 << (2*m*(d-h))), (d, r, h, w)
            inequalities += 1
        if r >= d:
            vs = []
            for root in range(r):
                rooted = ctx[root:] + ctx[:root]
                seen, v = set(), 0
                for j, context in enumerate(rooted):
                    if j >= r-d and context in seen:
                        v += 1
                    seen.add(context)
                vs.append(v)
            assert sum(vs) <= 2*d*m
            # a^r >= 2^(-2dm), with a = E_root 2^(-V).
            p = sum(1 << (d-v) for v in vs)
            q = r*(1 << d)
            assert p**r * (1 << (2*d*m)) >= q**r, (d, r, w)
            graded += 1
    return {"d": d, "r": r, "valid_rooted_words": valid,
            "entropy_deficit_checks": inequalities, "exact_graded_penalty_checks": graded}


@lru_cache(None)
def simple_necklaces(d, n):
    out = []
    for x in range(1 << n):
        w = bitword(x, n)
        rotations = [w[i:] + w[:i] for i in range(n)]
        if w != min(rotations) or len(set(rotations)) != n:
            continue
        ws = blocks(w, d)
        cs = blocks(w, d-1, 1)
        if len(set(ws)) != n or len(set(cs)) != n:
            continue
        types = tuple(type_key(w, h) for h in range(1, d+1))
        out.append((w, frozenset(ws), cs, frozenset(cs), types))
    return tuple(out)


def check_pair(d, r, s):
    assert d <= r <= s
    first, second = simple_necklaces(d, r), simple_necklaces(d, s)
    valid, shared, concavity_checks, deficit_checks, penalty_checks = 0, 0, 0, 0, 0
    for a in first:
        for b in second:
            if a[1] & b[1]:
                continue
            valid += 1
            m = len(a[3] & b[3])
            if m:
                shared += 1
            for h in range(1, d+1):
                c1, c2 = a[4][h-1], b[4][h-1]
                c = tuple(x+y for x, y in zip(c1, c2))
                n1, z1 = conditional_ratio(c1)
                n2, z2 = conditional_ratio(c2)
                nt, zt = conditional_ratio(c)
                assert n1*n2*zt <= nt*z1*z2, (d, r, s, h, a[0], b[0])
                concavity_checks += 1
                assert power_product(c) >= (1 << (2*m*(d-h)))
                deficit_checks += 1
            if m:
                sh = tuple(v in a[3] for v in b[2])
                vs = [sum(sh[(root+j) % s] for j in range(s-d, s)) for root in range(s)]
                assert sum(vs) == d*m
                p, q = sum(1 << (d-v) for v in vs), s*(1 << d)
                assert p**s * (1 << (d*m)) >= q**s
                penalty_checks += 1
    return {"d": d, "r": r, "s": s, "first_simple_necklaces": len(first),
            "second_simple_necklaces": len(second), "valid_disjoint_ordered_necklace_pairs": valid,
            "pairs_with_shared_contexts": shared, "exact_concavity_checks": concavity_checks,
            "exact_mixture_deficit_checks": deficit_checks, "exact_pair_penalty_checks": penalty_checks}


def main():
    start = time.monotonic()
    result = {"arithmetic": "Python integers; no floating entropy, no type hashing",
              "scope": "Finite ingredient checks only; not an asymptotic theorem certificate"}
    result["identity"] = [check_identity(d) for d in (3, 4)]
    print("identity", result["identity"], flush=True)
    result["types"] = check_all_types()
    print("types", result["types"], flush=True)
    result["single"] = [check_single_entropy(d,r) for d,r in [(3,6),(3,8),(4,8),(4,10),(4,12),(5,10),(5,12),(6,12)]]
    print("single checks complete", flush=True)
    result["pairs"] = [check_pair(d,r,s) for d,r,s in [(4,8,8),(5,10,10),(5,10,11),(5,10,12),(6,12,12),(6,12,13)]]
    print("pairs", result["pairs"], flush=True)
    result["elapsed_seconds"] = time.monotonic()-start
    result["all_passed"] = True
    path = Path(__file__).with_name("thorp_entropy_independent_audit_results.json")
    path.write_text(json.dumps(result, indent=2)+"\n")
    print(str(path), flush=True)


if __name__ == "__main__":
    main()
