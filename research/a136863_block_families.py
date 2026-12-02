"""Check separated blocks, nonterminating rationals and repeated-word templates for A136863."""

import argparse
from collections import Counter
from functools import cache
from itertools import product
from math import gcd, isqrt, prod
from subprocess import check_output

from a136863_leading import ceiling_allowed


D = (0, 1, 4, 7)


def allowed(x):
    return all(c in "0147" for c in str(x))


def quadratic_blocks():
    for lo, hi in [(1, 1), (1, 1071), (1071, 1071)]:
        residues = [0]
        counts = []
        for p in (1, 10, 100):
            residues = [
                y for x in residues for d in D for y in (x + d*p,)
                if all(t // p % 10 in D for t in (2*lo*y, 2*hi*y, y*y + 2*lo*hi))
            ]
            counts.append(len(residues))
        assert not residues
        print("quadratic", lo, hi, counts)


@cache
def factors(n):
    values = tuple(map(int, check_output(["factor", str(n)]).split()[1:]))
    assert prod(values) == n and all(2 <= x <= n for x in values)
    return values


@cache
def prove_prime(p):
    if p <= 10**7:
        return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))
    divisors = set(factors(p-1))
    assert all(prove_prime(q) for q in divisors)
    # An element of order p-1 modulo p proves p is prime.
    return any(pow(a, p-1, p) == 1 and
               all(pow(a, (p-1)//q, p) != 1 for q in divisors)
               for a in range(2, 1000))


def short_periods():
    cyclotomic = {}
    prime_parts = {}
    candidates = set()
    for k in range(1, 37):
        proper = [j for j in range(1, k) if k % j == 0]
        value = (10**k-1) // prod(cyclotomic[j] for j in proper)
        cyclotomic[k] = value
        prime_parts[k] = Counter(factors(value))
        assert all(prove_prime(p) for p in prime_parts[k])
        fs = Counter({3: 1})
        for j in proper + [k]:
            fs.update(prime_parts[j])
        assert prod(p**e for p, e in fs.items()) == 3*(10**k-1)
        bound = prod(p**(e//2) for p, e in fs.items())
        candidates.update(d for d in range(2, bound+1) if bound % d == 0)
    assert sorted(candidates) == [3, 9, 11, 27, 33]
    print("periods 1..36, candidate denominators", sorted(candidates))


def inside_orbit(r, q):
    t = r
    while True:
        d, t = divmod(10*t, q)
        if d not in D:
            return False
        if t == r:
            return True


def smooth_denominators():
    n = 10**6
    sieve = bytearray([1]) * (n+1)
    sieve[:2] = b"\0\0"
    for p in range(2, isqrt(n)+1):
        if sieve[p]:
            sieve[p*p::p] = bytes((n-p*p)//p+1)
    exceptional = [p for p in range(3, n+1, 2)
                   if sieve[p] and pow(10, p-1, p*p) == 1]
    assert exceptional == [3, 487]
    assert pow(10, 486, 487**2) == 1 and pow(10, 486, 487**3) != 1
    assert pow(10, 243, 487) != 1 and pow(10, 162, 487) != 1
    for q in [3] + [487*3**s for s in range(5)]:
        assert not any(inside_orbit(r, q) for r in range(1, q) if gcd(r, q) == 1)
    print("primes up to 1000000, exceptional primes", exceptional)


def word_values(width):
    return [int("".join(map(str, ds))) for ds in product(D, repeat=width)]


def test_periodic_templates():
    # P and S have at most eight digits each. Leading/trailing zeroes inside W
    # or S belong to their word, so retain their widths separately.
    prefixes = {0}
    suffixes = [(0, 1)]
    for w in range(1, 9):
        for x in word_values(w):
            if x:
                prefixes.add(x)
            if x % 10 == 1 and allowed(x*x % (10**w)):
                suffixes.append((x, 10**w))
    prefixes = [x for x in prefixes if 81*ceiling_allowed(x*x) <= (9*x+7)**2]
    solutions = set()
    roots = tests = longest = 0
    for w in range(1, 9):
        radix = 10**w
        for word in word_values(w):
            if word == 0:
                continue
            for p in prefixes:
                roots += 1
                prefix = p*radix + word
                while True:
                    prefix = prefix*radix + word
                    if 81*ceiling_allowed(prefix*prefix) > (9*prefix+7)**2:
                        break
                    for s, scale in suffixes:
                        x = prefix*scale + s
                        if x % 10 == 1:
                            tests += 1
                            longest = max(longest, len(str(x)))
                            if allowed(x*x):
                                solutions.add(x)
    print("periodic words", roots, "roots,", tests, "exact squares,",
          "longest", longest, "digits, solutions", sorted(solutions))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--periods", action="store_true", help="requires GNU factor")
    parser.add_argument("--templates", action="store_true")
    args = parser.parse_args()
    quadratic_blocks()
    smooth_denominators()
    if args.periods:
        short_periods()
    if args.templates:
        test_periodic_templates()
