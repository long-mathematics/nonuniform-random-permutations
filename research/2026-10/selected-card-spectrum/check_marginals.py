"""Exact switch enumeration and forward/reverse Schur bounds on ordered tuples."""
from fractions import Fraction
from itertools import permutations, product
from collections import Counter


def switches(n):
    for bits in product((0,1), repeat=n//2):
        yield tuple(2*(i%(n//2))+((i//(n//2))^bits[i%(n//2)]) for i in range(n))


def reverse(p):
    return tuple(p.index(i) for i in range(len(p)))


def parity(p):
    return sum(x>y for i,x in enumerate(p) for y in p[i+1:]) % 2


def projected(positions, choices):
    rows = []
    for start in positions:
        hist=Counter(tuple(p[i] for i in start) for p in choices)
        rows.append([Fraction(hist[end],len(choices))-Fraction(1,len(positions)) for end in positions])
    return rows


for n in (4,8):
    signs=Counter(parity(p) for p in switches(n))
    assert signs[0] == signs[1] == 2**(n//2-1)
n = 4
first=list(switches(n))
two=[tuple(v[u[i]] for i in range(n)) for u,v in product(first,repeat=2)]
checks=0
for choices in (first,two):
    for q in range(1,4):
        states=list(permutations(range(n),q))
        a=projected(states,choices)
        at=projected(states,[reverse(p) for p in choices])
        assert at==list(map(list,zip(*a)))
        assert all(sum(row)==0 for row in a+at)
        schur_squared=max(sum(map(abs,row)) for row in a)*max(sum(map(abs,row)) for row in at)
        for degree in (1,2,3):
            v=[(j+1)**degree for j in range(len(states))]
            norm_squared=sum(sum(x*y for x,y in zip(row,v))**2 for row in a)
            assert norm_squared <= schur_squared*sum(t*t for t in v)
            checks+=1
print(f"Two exact sign laws, six forward/reverse operator pairs and {checks} Schur comparisons")
