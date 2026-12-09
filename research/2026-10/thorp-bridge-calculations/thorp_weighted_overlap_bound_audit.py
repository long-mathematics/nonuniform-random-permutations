"""Exact finite audit of a weighted Thorp overlap bound.

Checks the entropy inequality 2**(2*d*D) <= L**L, the primitive-
configuration collision bound, and the resulting joint-moment bound.
All inequalities are checked using integers, not floating-point arithmetic.
Finite tests do not establish the general theorem; its proof is analytic.

Run with Python 3.10 or later; no external packages are required.
"""
from collections import Counter
from math import prod

def partitions(n, minimum=1):
    if not n:
        yield ()
    for a in range(minimum,n+1):
        for rest in partitions(n-a,a):
            yield (a,)+rest

def primitive_necklace_count(r):
    # Number of primitive rooted words, by elementary divisor recursion.
    def primitive_words(n):
        return (1<<n)-sum(primitive_words(a) for a in range(1,n) if n%a==0)
    return primitive_words(r)//r

def falling(n,a):
    return prod(n-j for j in range(a)) if a<=n else 0

def audit(d,lengths):
    L=sum(lengths);den=1<<L;N=1<<d
    weighted=base=collisions=0
    for w in range(den):
        necklaces=set();windows=[];offset=0;B=True
        for r in lengths:
            bits=tuple((w>>(offset+i))&1 for i in range(r))
            rotations={bits[i:]+bits[:i] for i in range(r)}
            key=(r,min(rotations))
            if len(rotations)!=r or key in necklaces:B=False
            necklaces.add(key)
            for i in range(r):
                window=0
                for t in range(d):window=(window<<1)|bits[(i+t)%r]
                windows.append(window)
            offset+=r
        contexts={a&((1<<(d-1))-1) for a in windows}
        if B:
            base+=1
            collisions+=(len(contexts)<L)
        if len(set(windows))==L:
            assert B
            D=L-len(contexts)
            assert (1<<(2*d*D))<=L**L,(d,lengths,w,D)
            weighted+=1<<D
    expected=prod(r**a*falling(primitive_necklace_count(r),a)
                  for r,a in Counter(lengths).items())
    assert base==expected
    assert N*collisions<=den*L*(L-1),(d,lengths,'collision bound')
    difference=abs(weighted-base)
    # Raise the analytic bound to its integer power 2d.
    assert (N*difference)**(2*d)<=(den*L*(L-1))**(2*d)*L**L
    if L<=d:assert weighted==base
    return weighted,den

if __name__=='__main__':
    cases=0
    for d in range(2,9):
        for L in range(1,9):
            for lengths in partitions(L):
                audit(d,lengths);cases+=1
    print(f'Joint-length configurations checked exactly: {cases}')
    for d in range(2,11):
        r=d+1
        numerator,denominator=audit(d,(r,))
        phi=sum(__import__('math').gcd(a,r)==1 for a in range(1,r+1))
        expected=r*(primitive_necklace_count(r)+phi)
        assert numerator==expected
    print('Additional first-overlap totient checks: 9')
    print('All exact checks passed.')
