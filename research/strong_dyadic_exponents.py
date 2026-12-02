"""Find all exponents a for which N=m*2**a is strongly pseudoperfect, for fixed odd m."""

import argparse
from functools import lru_cache
from math import isqrt


def divisors(n):
    small = [d for d in range(1, isqrt(n) + 1) if n % d == 0]
    return small + [n // d for d in reversed(small) if d * d != n]


def exponent_pattern(m):
    """Return the acceptance flags and cycle start. Each pair of flags refers to exponents 2k-1 and 2k, respectively."""
    if m < 1 or m % 2 == 0:
        raise ValueError("m must be a positive odd integer")
    factors = divisors(m)
    bound = sum(factors)
    sums = {(0, 0)}
    middle_sums = {0}
    for d in factors:
        sums |= {(u + d, v + m // d) for u, v in sums}
        if d * d <= m:
            weight = d if d * d == m else d + m // d
            middle_sums |= {s + weight for s in middle_sums}

    @lru_cache(maxsize=None)
    def successors(state):
        left, right = state
        return [
            ((left + u) // 2, 2 * right - v)
            for u, v in sums
            if (left + u) % 2 == 0 and 0 <= 2 * right - v <= bound
        ]

    states = frozenset({(0, m)})
    history = {}
    flags = []
    while states not in history:
        history[states] = len(flags)
        flags.append((
            any(left == right for left, right in states),
            any(2 * right - left in middle_sums for left, right in states),
        ))
        states = frozenset(t for state in states for t in successors(state))
    return flags, history[states]


def accepts(pattern, a):
    if a < 0:
        raise ValueError("The exponent must be nonnegative")
    flags, start = pattern
    k = (a + 1) // 2
    if k >= len(flags):
        k = start + (k - start) % (len(flags) - start)
    return flags[k][int(a % 2 == 0)]


def direct_check(m, a):
    n = m * 2**a
    reachable = 1
    for d in divisors(n):
        if d * d > n:
            break
        weight = d if d * d == n else d + n // d
        reachable |= reachable << weight
    return bool((reachable >> (2 * n)) & 1)


def describe(m):
    pattern = exponent_pattern(m)
    flags, start = pattern
    period = 2 * (len(flags) - start)
    first = max(0, 2 * start - 1)
    for a in range(9):
        if accepts(pattern, a) != direct_check(m, a):
            raise AssertionError((m, a))
    tail = [accepts(pattern, first + i) for i in range(period)]
    # Shorten the output period and move its starting point back as far as the data certify.
    for candidate in range(1, period + 1):
        if period % candidate == 0 and all(
            tail[i] == tail[i % candidate] for i in range(period)
        ):
            period = candidate
            break
    while first and accepts(pattern, first - 1) == accepts(pattern, first - 1 + period):
        first -= 1
    before = [a for a in range(first) if accepts(pattern, a)]
    residues = sorted({a % period for a in range(first, first + period) if accepts(pattern, a)})
    return first, period, before, residues


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("m", type=int, nargs="+")
    for m in parser.parse_args().m:
        print(m, describe(m))
