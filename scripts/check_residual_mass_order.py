#!/usr/bin/env python3
"""Exact finite checks of cached-mass order from the Plackett--Luce law.

Enumerates permutations directly; does not use the crossing/Jensen proof.
Finite checks are regression evidence, not an asymptotic or general proof.
"""
from fractions import Fraction as F
from itertools import permutations
import json


def law(p):
    for perm in permutations(range(len(p))):
        probability, mass = F(1), F(0)
        masses = []
        for i in perm:
            probability *= p[i] / (1 - mass)
            mass += p[i]
            masses.append(mass)
        yield probability, masses[:-1]


def observables(m):
    weighted = sum(F(i + 1) * x for i, x in enumerate(m))
    answer = list(m) + [sum(m), weighted, weighted**2]
    answer += [max(F(0), weighted - F(k, 3)) for k in range(1, 13)]
    # Jointly convex increasing costs that are not sums of scalar costs.
    answer += [max(m[0], 2 * m[-1] - F(1, 2)), max(m[0] + m[-1], 2 * m[len(m)//2])]
    return answer


def main():
    profiles = [(7, 3), (49, 49, 2), (1, 3, 7), (1, 2, 4, 8),
                (1, 1, 3, 3, 9), (1, 2, 3, 4, 7, 11)]
    comparisons = 0
    for weights in profiles:
        p = [F(w, sum(weights)) for w in weights]
        n = len(p)
        previous = None
        for theta in map(F, (0, F(1, 4), F(1, 2), F(3, 4), 1)):
            q = [F(1, n) + theta * (x - F(1, n)) for x in p]
            total = F(0)
            values = None
            for probability, masses in law(q):
                total += probability
                v = observables(masses)
                if values is None:
                    values = [F(0)] * len(v)
                values = [a + probability * b for a, b in zip(values, v)]
            assert total == 1
            if previous is not None:
                assert all(a <= b for a, b in zip(previous, values)), (weights, theta)
                assert all(previous[i] < values[i] for i in range(n - 1))
                comparisons += len(values)
            previous = values
    # The manuscript's boundary examples rule out stronger incorrect orders.
    p = [F(98, 100), F(1, 100), F(1, 100)]
    assert sum(x * (1 - x)**10 for x in p) > F(2, 3)**10
    variance = lambda d: d*d - 4*d**4
    assert variance(F(2, 5)) > variance(F(49, 100))
    print(json.dumps({"profiles": len(profiles), "exact_order_comparisons": comparisons,
                      "boundary_examples": 2, "status": "passed"}, sort_keys=True))


if __name__ == "__main__":
    main()
