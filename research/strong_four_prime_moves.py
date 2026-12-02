"""A finite certificate for Wang–Zelinsky Q21 on four-prime supports."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt, prod

from strong_middle_moves import core_bound, divisors


def examine(support, *, tail=False):
    counts = Counter()
    caps = (4, 3, 1, 1)
    for exps in product(*(range(1,e+1) for e in caps)):
        upper = prod(F(p,p-1) if e == cap else F(p**(e+1)-1,(p-1)*p**e)
                     for p,e,cap in zip(support,exps,caps))
        if upper <= 3:
            counts['abundance'] += 1
            continue
        parts = [p**e for p,e in zip(support,exps)]
        cores = [prod(parts[:3])]
        if not tail:
            cores.extend((parts[0]*parts[1]*parts[3],
                          parts[0]*parts[2]*parts[3], prod(parts)))
        if any(core_bound(L,24) >= upper-3 for L in cores):
            counts['degree 24'] += 1
            continue
        assert not tail and tuple(support)==(2,3,5,7) and exps==(4,3,1,1)
        L = prod(parts)
        value = core_bound(L,28)
        assert value == F(4225,3024) and value > upper-3 == F(11,8)
        counts['degree 28'] += 1
    return counts


def small_inputs(limit):
    counts = Counter()
    for n in range(2, limit+1):
        ds = divisors(n)
        if sum(ds) < 3*n+1:
            continue
        counts['abundance at least 3n+1'] += 1
        possible = 1
        mask = (1 << (2*n+1))-1
        for d in ds:
            if not 1 < d <= isqrt(n):
                continue
            weight = d if d*d==n else d+n//d
            possible |= (possible << weight) & mask
        if possible >> (2*n) & 1:
            counts['endpoint-free representation'] += 1
            assert possible >> (n-1) & 1
    return counts


def main():
    primes = [p for p in range(5,101) if all(p%d for d in range(2,isqrt(p)+1))]
    without_three = Counter()
    finite = Counter()
    tails = Counter()
    for q in primes:
        if q >= 53:
            break
        tails.update(examine((2,3,q,101),tail=True))
        for r in primes:
            if r > q:
                finite.update(examine((2,3,q,r)))
    for r in primes:
        if 7 < r < 36:
            without_three.update(examine((2,5,7,r)))
    print('Without 3:', dict(without_three), 'With 3 finite:',dict(finite),
          'With 3 and r>=101:',dict(tails))
    print('Small n=2..3136:',dict(small_inputs(56**2)))


if __name__=='__main__':
    main()
