"""Finite checks for the smooth-denominator corollary; no integer-length search."""

from math import gcd, isqrt


def primes_through(bound):
    return [p for p in range(2, bound + 1)
            if all(p % d for d in range(2, isqrt(p) + 1))]


def decimal_cycles(q):
    seen = set()
    total = allowed = 0
    for numerator in range(1, q):
        if gcd(numerator, q) != 1 or numerator in seen:
            continue
        total += 1
        remainder = numerator
        good = True
        while remainder not in seen:
            seen.add(remainder)
            digit, remainder = divmod(10 * remainder, q)
            good = good and digit in (0, 1, 4, 7)
        allowed += good
    return total, allowed


exceptional = [p for p in primes_through(487) if p not in (2, 5)
               and pow(10, p - 1, p**2) == 1]
assert exceptional == [3, 487]
assert pow(10, 486, 487**2) == 1 and pow(10, 486, 487**3) != 1
assert all(pow(10, 486 // r, 487) != 1 for r in (2, 3))
print("exceptional primes", exceptional)
for q in [3] + [487 * 3**a for a in range(5)]:
    total, allowed = decimal_cycles(q)
    print(q, total, allowed)
    assert allowed == 0
