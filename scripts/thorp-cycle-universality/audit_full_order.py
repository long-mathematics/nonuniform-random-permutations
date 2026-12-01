#!/usr/bin/env python3
"""Exact finite checks for the two-path inputs and marked switching in Section 12."""
from collections import Counter
from itertools import combinations, product


def successors(d, table):
    half = 1 << (d - 1)
    return [
        2 * (x % half) + ((x // half) ^ ((table >> (x % half)) & 1))
        for x in range(2 * half)
    ]


def segment(next_state, root, steps):
    path = [root]
    for _ in range(steps):
        path.append(next_state[path[-1]])
    return tuple(path)


def sequential_edit(word, d, steps, feedback):
    half = 1 << (d - 1)
    path = [word >> steps]
    for shift in reversed(range(steps)):
        state = path[-1]
        context = state % half
        coin = (word >> shift) & 1
        bit = feedback.setdefault(context, (state // half) ^ coin)
        path.append(2 * context + ((state // half) ^ bit))
    return tuple(path)


def check_edit_and_coin_pairs(d, steps):
    size = 1 << d
    half = size // 2
    edited, ordinary, single, pairs = (Counter() for _ in range(4))
    width = d + steps
    words = range(1 << width)
    positions = list(product(range(steps), repeat=2))
    for a, b in product(words, repeat=2):
        feedback = {}
        first = sequential_edit(a, d, steps, feedback)
        second = sequential_edit(b, d, steps, feedback)
        edited[first, second] += 1
        # Read the unedited, preceding bit at the start of each d-window.
        hits = []
        for i, j in positions:
            first_state = (a >> (steps - i)) % size
            second_state = (b >> (steps - j)) % size
            if first_state ^ second_state == half:
                hits.append((i, j))
        single.update(hits)
        pairs.update(combinations(hits, 2))

    for table in range(1 << half):
        nxt = successors(d, table)
        paths = [segment(nxt, root, steps) for root in range(size)]
        ordinary.update(product(paths, repeat=2))
    coin_mass = len(words) ** 2
    ordinary_mass = (1 << half) * size**2
    assert ordinary.keys() == edited.keys()
    for paths, count in ordinary.items():
        assert count * coin_mass == edited[paths] * ordinary_mass
    for pos in positions:
        assert size * single[pos] == coin_mass
    for p, q in combinations(positions, 2):
        i, j = p
        a, b = q
        incompatible = i - j == a - b and abs(i - a) < d
        expected = 0 if incompatible else coin_mass
        assert size**2 * pairs[p, q] == expected


def cycle_data(nxt):
    """For each state store its period and the proper distance to its conjugate, or zero."""
    n = len(nxt)
    periods, distances = bytearray(n), bytearray(n)
    for root in range(n):
        if periods[root]:
            continue
        orbit = []
        x = root
        while not orbit or x != root:
            orbit.append(x)
            x = nxt[x]
        positions = {x: i for i, x in enumerate(orbit)}
        for i, x in enumerate(orbit):
            periods[x] = len(orbit)
            other = positions.get(x ^ (n // 2))
            if other is not None:
                distances[x] = (other - i) % len(orbit)
    return periods, distances


def check_switches(d):
    size = 1 << d
    half = size // 2
    tables = range(1 << half)
    data = [cycle_data(successors(d, f)) for f in tables]
    for f, (period, distance) in enumerate(data):
        for u, r in enumerate(period):
            v = u ^ half
            g = f ^ (1 << (u % half))
            joined_period, joined_distance = data[g]
            if distance[u] == 0:
                assert joined_period[v] == r + period[v]
                assert joined_distance[v] == r
            else:
                assert joined_distance[v] == 0
                assert joined_period[v] == distance[u]
            assert (g ^ (1 << (v % half)), v ^ half) == (f, u)
    return len(tables) * size


def check_charging(d):
    size = 1 << d
    for f in range(1 << (size // 2)):
        nxt = successors(d, f)
        _, distance = cycle_data(nxt)
        # The longer window exercises repeated visits and offsets modulo the period.
        for s in (2, size + 1):
            visits = [Counter(segment(nxt, root, s - 1)) for root in range(size)]
            contacts = [[sum(n * second[u ^ (size // 2)] for u, n in first.items())
                         for second in visits] for first in visits]
            assert sum(map(sum, contacts)) == size * s**2
            for r in range(1, size + 1):
                total = 0
                for root in range(size):
                    path = segment(nxt, root, 2 * r + 2 * s + size)
                    # Translate the band by a multiple of this root's period.
                    period = path.index(root, 1)
                    band = {path[j % period] for j in range(r - s, 2 * r + s)}
                    total += sum(contacts[root][y] for y in band)
                marked = sum(r <= h < 2 * r for h in distance)
                assert marked * s**2 <= total


if __name__ == '__main__':
    for d, steps in ((2, 3), (3, 4)):
        check_edit_and_coin_pairs(d, steps)
        print(f'd={d}, s={steps}: exact shared-table editing law and coin overlaps passed')
    for d in range(2, 5):
        check_charging(d)
    print('d=2..4: exact mean and dyadic charging before the cap passed')
    total = sum(check_switches(d) for d in range(2, 6))
    print(f'd=2..5: {total:,} oriented table/state switches passed')
