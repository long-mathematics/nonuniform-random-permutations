#!/usr/bin/env python3
"""Exact finite checks of the LRU logarithmic-growth derivative identity.

Differentiate the full size-biased permutation probabilities directly, and
compare with the occupancy-kernel formula. These finite checks supplement,
and do not prove, the general theorem.
"""
from fractions import Fraction as F
from itertools import combinations, permutations


def kernel(p, i, k, capacity):
    others = [j for j in range(len(p)) if j not in (i, k)]
    value = F(0)
    for early in combinations(others, capacity - 1):
        late = set(others) - set(early)
        base = p[i] + p[k] + sum((p[j] for j in late), F(0))
        for size in range(len(early) + 1):
            for subset in combinations(early, size):
                rate = base + sum((p[j] for j in subset), F(0))
                value += F((-1) ** size, 1) / rate ** 2
    return value


def check(weights, growth):
    n = len(weights)
    p = [F(w, sum(weights)) for w in weights]
    mean = sum((p[i] * growth[i] for i in range(n)), F(0))
    g = [F(x) - mean for x in growth]
    v = [p[i] * g[i] for i in range(n)]
    occupancies = [[F(0) for _ in p] for _ in range(n - 1)]
    hits, derivatives = [F(0)] * (n - 1), [F(0)] * (n - 1)
    for order in permutations(range(n)):
        probability, score = F(1), F(0)
        remaining_mass, remaining_derivative = F(1), F(0)
        for i in order:
            probability *= p[i] / remaining_mass
            score += v[i] / p[i] - remaining_derivative / remaining_mass
            remaining_mass -= p[i]
            remaining_derivative -= v[i]
        for c in range(1, n):
            cached = order[:c]
            mass = sum((p[i] for i in cached), F(0))
            hits[c - 1] += probability * mass
            derivatives[c - 1] += probability * (
                score * mass + sum((v[i] for i in cached), F(0)))
            for i in cached:
                occupancies[c - 1][i] += probability
    ordered = all((p[i] - p[k]) * (g[i] - g[k]) >= 0
                  for i, k in combinations(range(n), 2))
    strict = any((p[i] - p[k]) * (g[i] - g[k]) > 0
                 for i, k in combinations(range(n), 2))
    for c in range(1, n):
        pi = occupancies[c - 1]
        formula = sum((p[i] * p[k] * (g[i] - g[k]) *
                       (pi[i] - pi[k] + (p[i] - p[k]) * kernel(p, i, k, c))
                       for i, k in combinations(range(n), 2)), F(0))
        assert formula == derivatives[c - 1], (weights, growth, c)
        if ordered:
            assert formula >= 0
            if strict:
                assert formula > 0
        gap = hits[c - 1] - F(c, n)
        bound = F(n - c, n - 1) * sum((x - F(1, n)) ** 2 for x in p)
        assert gap >= bound
    return n - 1


def main():
    profiles = [[1, 1], [1, 3], [1, 2, 4], [1, 1, 5, 8],
                [1, 2, 4, 7, 13], [1, 1, 2, 3, 5, 8]]
    identities = 0
    for weights in profiles:
        for growth in [weights, [F(1) - F(1, w) for w in weights],
                       list(reversed(range(len(weights)))), [1] * len(weights)]:
            identities += check(weights, growth)
    print(f"Passed {identities} exact derivative identities and quadratic bounds "
          f"over {len(profiles)} profiles (N=2 through 6).")


if __name__ == '__main__':
    main()
