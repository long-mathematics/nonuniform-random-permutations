"""Independent enumeration for the two finite permutation calculations."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import comb, factorial, perm, prod


def check_boards():
    n = 3
    cells = list(product(range(n), repeat=2))
    perms = list(permutations(range(n)))
    count = 0
    for size in range(len(cells)+1):
        for board in combinations(cells, size):
            hits = [sum(p[i]==j for i,j in board) for p in perms]
            for order in range(n+1):
                rooks = sum(len({i for i,j in subset}) == len({j for i,j in subset}) == order
                            for subset in combinations(board,order))
                assert Q(sum(comb(h,order) for h in hits),len(perms)) == Q(rooks,perm(n,order))
            if board == ((1,2),(2,0),(2,1)):
                assert Q(sum(h>=2 for h in hits),len(perms)) == Q(1,3)
            if board == ((0,0),(1,1),(2,2)):
                assert Q(sum(h>=2 for h in hits),len(perms)) == Q(1,6)
            count += 1
    return count


def cycle_type(p):
    remaining=set(range(len(p)))
    cycles=Counter()
    while remaining:
        i=next(iter(remaining))
        length=0
        while i in remaining:
            remaining.remove(i)
            i=p[i]
            length+=1
        cycles[length]+=1
    return tuple(cycles[j] for j in range(1,len(p)+1))


def check_cycles():
    cycle_counts = [Counter({0:1})]
    conditional_tests = 0
    for n in range(1,9):
        types=Counter(cycle_type(p) for p in permutations(range(n)))
        counts=Counter()
        for t,freq in types.items():
            counts[sum(t)] += freq
            assert freq * prod(j**c * factorial(c) for j,c in enumerate(t,1)) == factorial(n)
        cycle_counts.append(counts)
        for marks in product(range(3), repeat=min(3,n)):
            s=sum(j*a for j,a in enumerate(marks,1))
            if s>n: continue
            moments=defaultdict(int)
            for t,freq in types.items():
                moments[sum(t)] += freq * prod(perm(c,a) for c,a in zip(t,marks))
            for k,number in counts.items():
                pn = Q(number, factorial(n))
                prev = Q(cycle_counts[n-s][k-sum(marks)],factorial(n-s))
                factor = prod(Q(1,j**a) for j,a in enumerate(marks,1))
                assert Q(moments[k],number) == factor*prev/pn
                conditional_tests+=1
    return conditional_tests


if __name__ == '__main__':
    print(f'Checked all {check_boards()} three-by-three boards and {check_cycles()} conditional factorial moments through n=8.')
