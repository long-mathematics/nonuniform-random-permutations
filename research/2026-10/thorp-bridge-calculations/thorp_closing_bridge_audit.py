#!/usr/bin/env python3
"""Exact small-case checks for the Thorp forced-closure change of measure.

The proof, not these tests, establishes the asymptotic results.  Uses only the
Python standard library.  Output probabilities are exact fractions.
"""
from __future__ import annotations
import itertools
import math
from fractions import Fraction
from collections import defaultdict


def permutation(d: int, f: int) -> list[int]:
    mask = (1 << (d - 1)) - 1
    return [((x & mask) << 1) | ((x >> (d - 1)) ^ ((f >> (x & mask)) & 1))
            for x in range(1 << d)]


def cycles_of(p: list[int]) -> list[list[int]]:
    seen: set[int] = set()
    out: list[list[int]] = []
    for x in range(len(p)):
        if x in seen:
            continue
        c: list[int] = []
        y = x
        while y not in seen:
            seen.add(y)
            c.append(y)
            y = p[y]
        out.append(c)
    return out


def root_statistics(d: int, rooted: list[list[int]]) -> tuple[int, bool, bool]:
    """V = known feedback queries in the final d steps of each rooted cycle."""
    mask = (1 << (d - 1)) - 1
    seen: set[int] = set()
    v = 0
    internal = False
    for c in rooted:
        local: set[int] = set()
        for t, x in enumerate(c):
            z = x & mask
            if z in local:
                internal = True
            local.add(z)
            if t >= len(c) - d and z in seen:
                v += 1
            seen.add(z)
    bad = len(seen) < sum(map(len, rooted))
    return v, bad, internal


def original_sum(d: int, lengths: tuple[int, ...]) -> dict:
    """Enumerate feedback functions and successful distinct cycle families."""
    total_roots = 0
    bad_roots = 0
    forced_mass_times_nf = Fraction(0)
    forced_bad_times_nf = Fraction(0)
    cross_roots = 0
    forced_cross_times_nf = Fraction(0)
    max_entropy_ratio = 0.0
    max_clean_pair_ratio = 0.0
    nf = 1 << (1 << (d - 1))
    k = len(lengths)
    K = (k ** k) * math.prod(lengths)
    for f in range(nf):
        cs = cycles_of(permutation(d, f))
        choices = [[i for i, c in enumerate(cs) if len(c) == r] for r in lengths]
        for idx in itertools.product(*choices):
            if len(set(idx)) < k:
                continue
            family = [cs[i] for i in idx]
            Vs = []
            clean_pair = True
            for shifts in itertools.product(*(range(len(c)) for c in family)):
                rooted = [c[t:] + c[:t] for c, t in zip(family, shifts)]
                v, bad, internal = root_statistics(d, rooted)
                Vs.append(v)
                total_roots += 1
                bad_roots += int(bad)
                weight = Fraction(1, 1 << v)
                forced_mass_times_nf += weight
                if bad:
                    forced_bad_times_nf += weight
                if k == 2 and bad and not internal:
                    cross_roots += 1
                    forced_cross_times_nf += weight
                clean_pair &= not internal
            ev = sum(Vs) / len(Vs)
            assert ev <= math.log2(K) + 1e-12
            assert sum((Fraction(1, 1 << v) for v in Vs), Fraction(0)) / len(Vs) >= Fraction(1, K)
            max_entropy_ratio = max(max_entropy_ratio, ev / math.log2(K))
            if k == 2 and clean_pair:
                bound = math.log2(2 * math.sqrt(math.prod(lengths)))
                assert ev <= bound + 1e-12
                max_clean_pair_ratio = max(max_clean_pair_ratio, ev / bound)
    return {
        'Q': Fraction(total_roots, nf),
        'Q_bad': Fraction(bad_roots, nf),
        'P_forced': forced_mass_times_nf / nf,
        'P_forced_bad': forced_bad_times_nf / nf,
        'Q_cross_clean': Fraction(cross_roots, nf),
        'P_forced_cross_clean': forced_cross_times_nf / nf,
        'max_entropy_ratio': max_entropy_ratio,
        'max_clean_pair_ratio': max_clean_pair_ratio,
    }


def force_from_seed(d: int, lengths: tuple[int, ...], seed: int) -> tuple[bool, bool]:
    """Use L fair bits: d initial bits and r-d proposed open bits per cycle.

    At closing steps fresh feedback bits are set to force closure.  At open
    steps repeated feedback queries ignore their unused proposal bits.
    """
    mask = (1 << (d - 1)) - 1
    feedback: dict[int, int] = {}
    visited: set[int] = set()
    shift = 0
    bad = False
    for r in lengths:
        bits = [(seed >> (shift + t)) & 1 for t in range(r)]
        shift += r
        root = 0
        for bit in bits[:d]:
            root = (root << 1) | bit
        x = root
        for t in range(r):
            if x in visited:
                return False, bad
            visited.add(x)
            z = x & mask
            incoming = x >> (d - 1)
            closing = t >= r - d
            required = bits[t - (r - d)] if closing else bits[d + t]
            if z in feedback:
                bad = True
                output = incoming ^ feedback[z]
                if closing and output != required:
                    return False, bad
            else:
                output = required
                feedback[z] = incoming ^ output
            x = (z << 1) | output
        if x != root:
            return False, bad
    return True, bad


def reference_collision(d: int, lengths: tuple[int, ...], seed: int) -> bool:
    seen: set[int] = set()
    shift = 0
    for r in lengths:
        bits = [(seed >> (shift + t)) & 1 for t in range(r)]
        shift += r
        for t in range(r):
            z = 0
            for a in range(1, d):
                z = (z << 1) | bits[(t + a) % r]
            if z in seen:
                return True
            seen.add(z)
    return False


def check_case(d: int, lengths: tuple[int, ...]) -> dict:
    assert tuple(sorted(lengths)) == lengths
    assert min(lengths) >= d
    L = sum(lengths)
    assert L <= (1 << d)
    original = original_sum(d, lengths)
    successes = bad_successes = collisions = 0
    for seed in range(1 << L):
        success, bad = force_from_seed(d, lengths, seed)
        collision = reference_collision(d, lengths, seed)
        successes += success
        bad_successes += success and bad
        collisions += collision
        assert not (success and bad) or collision
    forced = Fraction(successes, 1 << L)
    forced_bad = Fraction(bad_successes, 1 << L)
    delta = Fraction(collisions, 1 << L)
    assert forced == original['P_forced']
    assert forced_bad == original['P_forced_bad']
    K = len(lengths) ** len(lengths) * math.prod(lengths)
    assert original['Q_bad'] <= K * delta
    assert original['Q'] - original['Q_bad'] == 1 - delta
    if len(lengths) == 2:
        qcross = original['Q_cross_clean']
        pcross = original['P_forced_cross_clean']
        # Square the Jensen inequality to keep all arithmetic rational.
        assert qcross * qcross <= 4 * math.prod(lengths) * pcross * pcross
        assert pcross <= Fraction(2 * math.prod(lengths), 1 << d)
    if min(lengths) >= 2 * d:
        assert delta <= Fraction(L * (L - 1), 1 << d)
    return {'d': d, 'lengths': lengths, **original, 'reference_delta': delta}


def main() -> None:
    cases = [
        (2, (2,)), (2, (3,)), (2, (4,)), (2, (2, 2)),
        (3, (3,)), (3, (4,)), (3, (5,)), (3, (6,)),
        (3, (7,)), (3, (8,)), (3, (3, 3)), (3, (3, 4)),
        (3, (3, 5)), (3, (4, 4)),
        (4, (4,)), (4, (5,)), (4, (6,)), (4, (8,)), (4, (10,)),
        (4, (4, 4)), (4, (4, 5)), (4, (4, 6)), (4, (5, 6)),
        (4, (6, 6)), (4, (4, 4, 4)), (4, (4, 4, 5)), (4, (8, 8)),
    ]
    for d, lengths in cases:
        row = check_case(d, lengths)
        print(row, flush=True)
    print(f'PASS: {len(cases)} exact cases.', flush=True)


if __name__ == '__main__':
    main()
