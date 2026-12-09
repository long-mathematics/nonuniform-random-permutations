#!/usr/bin/env python3
"""Audit the protected-cut bridge for one fixed random Thorp feedback map.

This verifies deterministic implications and exact small change-of-measure
identities. It is NOT an asymptotic numerical proof. The probability estimate
uses Arratia--Canfield--Hales, arXiv:1903.09183, Theorems 2--3.

Run: python thorp_birthday_bridge_audit.py
Only the Python standard library is required.
"""
from __future__ import annotations
from collections import Counter, defaultdict
from fractions import Fraction
import itertools
import json
import math
import random
from typing import Any, Sequence


def linear_windows(bits: Sequence[int], width: int) -> list[int]:
    if width < 1 or len(bits) < width:
        raise ValueError('Invalid window width')
    mask = (1 << width) - 1
    value = 0
    out: list[int] = []
    for i, bit in enumerate(bits):
        value = ((value << 1) | bit) & mask
        if i + 1 >= width:
            out.append(value)
    return out


def circular_windows(bits: Sequence[int], width: int) -> list[int]:
    if not bits or width < 1:
        raise ValueError('Invalid circular word')
    extended = list(bits) + [bits[i % len(bits)] for i in range(width - 1)]
    return linear_windows(extended, width)[:len(bits)]


def sequential_edit(d: int, raw: list[int]) -> list[int]:
    out = raw[:d]
    x = linear_windows(out, d)[0]
    mask = (1 << (d - 1)) - 1
    f: dict[int, int] = {}
    for proposed in raw[d:]:
        v, incoming = x & mask, x >> (d - 1)
        if v in f:
            bit = incoming ^ f[v]
        else:
            bit = proposed
            f[v] = incoming ^ bit
        out.append(bit)
        x = ((x << 1) | bit) & ((1 << d) - 1)
    return out


def leftmost_repeats(bits: Sequence[int], width: int) -> set[tuple[int, int]]:
    seen: dict[int, list[int]] = defaultdict(list)
    result: set[tuple[int, int]] = set()
    for j, value in enumerate(linear_windows(bits, width)):
        for i in seen[value]:
            if i == 0 or bits[i - 1] != bits[j - 1]:
                result.add((i, j))
        seen[value].append(j)
    return result


def base_properties(d: int, raw: list[int], edited: list[int]) -> bool:
    """Properties implied by the published good event (not its definition)."""
    edits = [i for i, (a, b) in enumerate(zip(raw, edited)) if a != b]
    if any(y - x < d for x, y in zip(edits, edits[1:])):
        return False
    states = linear_windows(edited, d)
    if len(states) != len(set(states)):
        return False
    return leftmost_repeats(raw, d - 1) == leftmost_repeats(edited, d - 1)


def separated(values: list[int], marked: set[int]) -> bool:
    """Every marked occurrence is >2 bits from every other occurrence."""
    for i in marked:
        x = values[i]
        for j, y in enumerate(values):
            if i != j and (x ^ y).bit_count() <= 2:
                return False
    return True


def protected(d: int, lengths: tuple[int, ...], raw: list[int]) -> bool:
    h = d - 1
    linear_marked: set[int] = set()
    start = 0
    for j, r in enumerate(lengths):
        if j:
            linear_marked.update(range(start - d + 1, start + 1))
        start += r
    if not separated(linear_windows(raw, h), linear_marked):
        return False
    values: list[int] = []
    marked: set[int] = set()
    start = 0
    for r in lengths:
        word = raw[start:start + r]
        values.extend(circular_windows(word, h))
        marked.add(start)  # the last closing query uses the initial context
        marked.update(range(start + r - d + 1, start + r))
        start += r
    return separated(values, marked)


def force(d: int, lengths: tuple[int, ...], raw: list[int]) -> dict[str, Any]:
    if len(raw) != sum(lengths) or min(lengths) < d:
        raise ValueError('Inconsistent seed or cycle lengths')
    f: dict[int, int] = {}
    seen_states: set[int] = set()
    mask = (1 << (d - 1)) - 1
    known_closing = 0
    start = 0
    words: list[list[int]] = []
    context_lists: list[list[int]] = []
    for r in lengths:
        seed = raw[start:start + r]
        start += r
        root = linear_windows(seed[:d], d)[0]
        x = root
        word = seed[:d]
        contexts: list[int] = []
        for t in range(r):
            if x in seen_states:
                return {'success': False}
            seen_states.add(x)
            v, incoming = x & mask, x >> (d - 1)
            contexts.append(v)
            closing = t >= r - d
            required = seed[t - (r - d)] if closing else seed[d + t]
            if v in f:
                known_closing += int(closing)
                bit = incoming ^ f[v]
                if closing and bit != required:
                    return {'success': False}
            else:
                bit = required
                f[v] = incoming ^ bit
            if not closing:
                word.append(bit)
            x = (v << 1) | bit
        if x != root:
            return {'success': False}
        words.append(word)
        context_lists.append(contexts)
    counts = Counter(itertools.chain.from_iterable(context_lists))
    assert max(counts.values()) <= 2
    return {
        'success': True,
        'V': known_closing,
        'D': sum(v - 1 for v in counts.values()),
        'words': words,
        'simple': all(len(c) == len(set(c)) for c in context_lists),
        'cross': (len(set(context_lists[0]) & set(context_lists[1]))
                  if len(lengths) == 2 else 0),
    }


def audit_seed(d: int, lengths: tuple[int, ...], raw: list[int]) -> dict[str, int]:
    assert min(lengths) >= 2 * d
    edited = sequential_edit(d, raw)
    edits = sum(a != b for a, b in zip(raw, edited))
    counter = Counter(linear_windows(raw, d - 1))
    K = sum(c * (c - 1) // 2 for c in counter.values())
    good = base_properties(d, raw, edited) and protected(d, lengths, raw)
    out = {'tested': 1, 'good': int(good), 'good_with_edit': 0,
           'good_with_repeat': 0, 'good_with_cross_repeat': 0}
    if good:
        got = force(d, lengths, raw)
        assert got['success'], (d, lengths, 'failure on protected seed')
        assert got['V'] == 0
        assert list(itertools.chain.from_iterable(got['words'])) == edited
        assert got['D'] <= K
        out['good_with_edit'] = int(edits > 0)
        out['good_with_repeat'] = int(got['D'] > 0)
        out['good_with_cross_repeat'] = int(got['cross'] > 0)
    return out


def permutation(d: int, f: int) -> list[int]:
    mask = (1 << (d - 1)) - 1
    return [((x & mask) << 1) | ((x >> (d - 1)) ^ ((f >> (x & mask)) & 1))
            for x in range(1 << d)]


def cycles(p: list[int]) -> list[list[int]]:
    seen: set[int] = set()
    answer: list[list[int]] = []
    for x in range(len(p)):
        if x in seen:
            continue
        c: list[int] = []
        y = x
        while y not in seen:
            seen.add(y)
            c.append(y)
            y = p[y]
        answer.append(c)
    return answer


def exact_change_of_measure(d: int, lengths: tuple[int, ...]) -> dict[str, Any]:
    """Compare weighted ordinary histories to independent-seed forcing exactly."""
    assert lengths == tuple(sorted(lengths))
    nf = 1 << (1 << (d - 1))
    mask = (1 << (d - 1)) - 1
    ordinary = Counter()
    for f in range(nf):
        cs = cycles(permutation(d, f))
        choices = [[c for c in cs if len(c) == r] for r in lengths]
        for family in itertools.product(*choices):
            if len({min(c) for c in family}) < len(lengths):
                continue
            Ds = sum(lengths) - len(set(x & mask for c in family for x in c))
            simple = all(len(c) == len({x & mask for x in c}) for c in family)
            cross = (len({x & mask for x in family[0]} &
                         {x & mask for x in family[1]}) if len(family) == 2 else 0)
            Vs: list[int] = []
            for shifts in itertools.product(*(range(r) for r in lengths)):
                seen: set[int] = set()
                V = 0
                for c, shift in zip(family, shifts):
                    rooted = c[shift:] + c[:shift]
                    for t, x in enumerate(rooted):
                        v = x & mask
                        V += int(t >= len(c) - d and v in seen)
                        seen.add(v)
                Vs.append(V)
                w = Fraction(1, 1 << V)
                ordinary['all'] += w
                ordinary['repeated'] += w * int(Ds > 0)
                if len(lengths) == 1:
                    ordinary['dense'] += w * int(4 * d * Ds > lengths[0])
                if len(lengths) == 2:
                    ordinary['cross_simple'] += w * int(simple and cross > 0)
                    ordinary['cross_dense'] += w * int(simple and 2 * d * cross > lengths[1])
            a = sum((Fraction(1, 1 << V) for V in Vs), Fraction()) / len(Vs)
            if len(lengths) == 1:
                r = lengths[0]
                assert a >= Fraction(1, r)
                if 4 * d * Ds <= r:
                    assert a >= Fraction(1, 2)
            if len(lengths) == 2 and simple:
                r, s = lengths
                assert 4 * r * s * a * a >= 1
                if 2 * d * cross <= s:
                    assert a >= Fraction(1, 2)
    forced = Counter()
    L = sum(lengths)
    for seed in range(1 << L):
        raw = [(seed >> i) & 1 for i in range(L)]
        result = force(d, lengths, raw)
        if not result['success']:
            continue
        forced['all'] += 1
        forced['repeated'] += int(result['D'] > 0)
        if len(lengths) == 1:
            forced['dense'] += int(4 * d * result['D'] > lengths[0])
        if len(lengths) == 2:
            forced['cross_simple'] += int(result['simple'] and result['cross'] > 0)
            forced['cross_dense'] += int(result['simple'] and 2 * d * result['cross'] > lengths[1])
    answer: dict[str, Any] = {'d': d, 'lengths': lengths}
    for key in set(ordinary) | set(forced):
        lhs = ordinary[key] / nf
        rhs = Fraction(forced[key], 1 << L)
        assert lhs == rhs, (d, lengths, key, lhs, rhs)
        answer[key] = str(rhs)
    return answer


def main() -> None:
    exact = [exact_change_of_measure(d, rs) for d, rs in
             [(3, (6,)), (4, (8,)), (3, (3, 3)), (3, (3, 5)),
              (4, (4, 6)), (4, (8, 8))]]
    rng = random.Random(20261009)
    cases = [(18, (180,), 160), (20, (400,), 180),
             (24, (1500,), 180), (24, (700, 1100), 200),
             (26, (1400, 2100), 180), (28, (3000, 4500), 120)]
    rows = []
    totals: Counter[str] = Counter()
    for d, lengths, samples in cases:
        stats: Counter[str] = Counter()
        for _ in range(samples):
            raw = [rng.getrandbits(1) for _ in range(sum(lengths))]
            stats.update(audit_seed(d, lengths, raw))
        row = {'d': d, 'lengths': lengths, **stats}
        rows.append(row)
        totals.update(stats)
    assert totals['good_with_edit'] > 0
    assert totals['good_with_repeat'] > 0
    assert totals['good_with_cross_repeat'] > 0
    print(json.dumps({'status': 'PASS', 'exact_cases': exact,
                      'protected_cut_cases': rows, 'totals': dict(totals),
                      'scope': 'Exact finite change-of-measure checks and deterministic protected-cut implication tests; not an asymptotic simulation proof.'}, indent=2))


if __name__ == '__main__':
    main()
