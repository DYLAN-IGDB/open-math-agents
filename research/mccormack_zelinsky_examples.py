"""Verify certificates for Questions 42, 46 and 47 and the Giuga-number claim using the standard library."""

from math import isqrt, prod


def check(primes_and_powers, smaller, square_root=False, *, selected=False):
    factors = dict(primes_and_powers)
    assert len(factors) == len(primes_and_powers)
    assert all(p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))
               for p in factors)
    n = prod(p**k for p, k in factors.items())
    divisors = {1}
    for p, exp in factors.items():
        divisors = {d * p**i for d in divisors for i in range(exp + 1)}
    assert len(set(smaller)) == len(smaller)
    assert all(d in divisors and d * d < n for d in smaller)
    paired = set(smaller) | {n // d for d in smaller}
    if square_root:
        assert isqrt(n)**2 == n
        paired.add(isqrt(n))
    omitted = divisors - paired if selected else paired
    kept = divisors - omitted
    assert 1 in kept and n in kept and all(n // d in kept for d in kept)
    assert sum(kept) == 2*n
    print(n, len(divisors), len(omitted), sum(divisors), sum(omitted), sum(kept))
    return n, sum(divisors), sum(n // p for p in factors)


def can_omit(n, target):
    if target < 0:
        return False
    sums = {0}
    for d in range(1, isqrt(n) + 1):
        if n % d:
            continue
        partner = n // d
        weight = d if d == partner else d + partner
        sums |= {s + weight for s in sums if s + weight <= target}
    return target in sums


def first_near_and_strong(limit):
    sigma = [0] * (limit + 1)
    for d in range(1, limit + 1):
        for n in range(d, limit + 1, d):
            sigma[n] += d
    candidates = 0
    hits = []
    for n in range(2, limit + 1):
        t = sigma[n] - 2*n
        if not 0 < t < n or n % t:
            continue
        candidates += 1
        if can_omit(n, t):
            hits.append(n)
    return candidates, hits


def check_first_primary_and_giuga():
    limit = 66198
    reciprocal_sums = [0] * (limit + 1)
    for p in range(2, limit + 1):
        if reciprocal_sums[p]:
            continue
        for n in range(p, limit + 1, p):
            reciprocal_sums[n] += n // p
    weak_primary = [n for n in range(2, 47059) if (reciprocal_sums[n] + 1) % n == 0]
    giuga = [n for n in range(2, limit + 1)
             if reciprocal_sums[n] > 1 and (reciprocal_sums[n] - 1) % n == 0]
    assert weak_primary == [2, 6, 42, 1806, 47058]
    assert giuga == [30, 858, 1722, 66198]
    for candidates, expected in [(weak_primary, [6, 47058]), (giuga, [66198])]:
        strong = []
        for n in candidates:
            sigma = sum(d for d in range(1, n + 1) if n % d == 0)
            if can_omit(n, sigma - 2*n):
                strong.append(n)
        assert strong == expected
        print("Candidates", candidates, "strongly pseudoperfect among them", strong)


if __name__ == "__main__":
    n, _, s = check([(p, 1) for p in (2, 3, 11, 23, 31)],
                    [1, 2, 3, 22, 23, 31, 33, 93], selected=True)
    assert n == 47058 and s + 1 == n
    n, _, s = check([(p, 1) for p in (2, 3, 11, 17, 59)],
                    [1, 2, 3, 11, 33, 51, 66, 187], selected=True)
    assert n == 66198 and s - 1 == n
    check_first_primary_and_giuga()
    n, sigma, _ = check([(2, 9), (11, 1), (31, 1)], [8, 22, 32, 62, 64, 124, 176])
    assert n == 174592 and 0 < sigma - 2*n < n and n % (sigma - 2*n) == 0
    n, sigma, _ = check([(3, 4), (7, 2), (11, 2), (19, 2)],
                        [77, 513, 3267, 5643, 8379, 10773], square_root=True)
    assert n == 173369889 and 0 < sigma - 2*n < n and n % (sigma - 2*n) == 0
    n, _, s = check([(p, 1) for p in (2, 3, 11, 17, 101, 149, 3109)],
                    [3, 101, 187, 1717, 6666, 15049, 30098, 105706, 113322, 165539])
    assert n == 52495396602 and s + 1 == n
    n, _, s = check([(p, 1) for p in (2, 3, 7, 59, 163, 1381, 775807)],
                    [6, 7, 59, 163, 326, 354, 826, 2282, 9617, 9667, 19234,
                     450206, 775807, 13281077])
    assert n == 432749205173838 and s - 1 == n
    count, hits = first_near_and_strong(174592)
    assert count == 37 and hits == [174592]
    print("Least near-perfect and strongly pseudoperfect number", hits[0], "near-perfect numbers checked", count)
