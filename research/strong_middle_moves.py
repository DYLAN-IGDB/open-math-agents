"""Lower bounds for the reciprocal mass lost when all local changes fail."""

from fractions import Fraction
from functools import cache
from math import gcd, isqrt


def divisors(n):
    return sorted({z for d in range(1, isqrt(n)+1) if n % d == 0
                   for z in (d, n//d)})


def orbit_weight(q):
    return Fraction(1) if q == 1 else q + 1/q


@cache
def core_bound(core, degree):
    factors = divisors(core)
    integers = [d for d in factors if 1 < d <= degree]
    if not integers:
        return Fraction(0)
    weights = [core*d + core//d for d in integers]
    cutoff = 2*max(weights) - 2*core
    mask = (1 << (cutoff+1))-1

    # Every introduced orbit is specified by its ratio q >= 1.
    options = [(core, Fraction(1))]
    for b in factors:
        if b == 1:
            continue
        for a in factors:
            if a <= b or gcd(a,b) != 1:
                continue
            weight = core*a//b + core*b//a
            if weight <= cutoff:
                options.append((weight, Fraction(a,b)))
    options.sort()
    partial = [1]
    for weight, _ in options:
        partial.append(partial[-1] | ((partial[-1] << weight) & mask))

    def verified_change(indices):
        required = sum(weights[i] for i in indices) - 2*core
        if required < 0 or not (partial[-1] >> required & 1):
            return False
        # Recover every change used in the proof, then check it by independent
        # rational arithmetic before allowing its graph edge into the bound.
        ratios = set()
        for j in range(len(options)-1, -1, -1):
            if partial[j] >> required & 1:
                continue
            weight, q = options[j]
            required -= weight
            ratios.add(q)
        assert required == 0
        assert all(core % (q.numerator*q.denominator) == 0 for q in ratios)
        assert all(q == 1 or (q.denominator > 1 and 1 < q < 2*degree)
                   for q in ratios)
        removed = [Fraction(integers[i]) for i in indices]
        assert sum(map(orbit_weight, removed)) - sum(map(orbit_weight, ratios)) == 2
        return True

    penalties = [core//d for d in integers]
    forced = [i for i in range(len(integers)) if verified_change([i])]
    alive = [i for i in range(len(integers)) if i not in forced]
    edges = [(i,j) for i in alive for j in alive if i<j and verified_change([i,j])]
    vertices = sum(1 << i for i in alive)

    @cache
    def minimum_cover(v):
        for i,j in edges:
            if v & (1<<i) and v & (1<<j):
                return min(penalties[i]+minimum_cover(v ^ (1<<i)),
                           penalties[j]+minimum_cover(v ^ (1<<j)))
        return 0

    # A separate maximum-weight independent-set recurrence checks the result.
    neighbors = [0]*len(integers)
    for i,j in edges:
        neighbors[i] |= 1<<j
        neighbors[j] |= 1<<i

    @cache
    def maximum_independent(v):
        if not v:
            return 0
        bit = v & -v
        i = bit.bit_length()-1
        rest = v ^ bit
        return max(maximum_independent(rest),
                   penalties[i]+maximum_independent(rest & ~neighbors[i]))

    cover = minimum_cover(vertices)
    assert cover + maximum_independent(vertices) == sum(penalties[i] for i in alive)
    return Fraction(sum(penalties[i] for i in forced) + cover, core)
