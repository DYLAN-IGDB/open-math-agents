"""Verify the counterexample to McCormack–Zelinsky Question 39, and scan bases."""

import argparse
from itertools import combinations
from math import isqrt


def verify_certificate():
    m, prime = 240, 683
    assert all(prime % d for d in range(2, isqrt(prime) + 1))
    n = m * prime
    divisors = [d for d in range(1, m + 1) if m % d == 0]
    assert sum(divisors) == 744
    kept = [d for d in divisors if d not in (1, 12, 48)]
    witness = {v for d in kept for v in (d, n // d)}
    assert all(n % d == 0 and n // d in witness for d in witness)
    assert sum(witness) == 2 * n

    # Complement sets with ordinary sum 61. For an endpoint representation
    # the complement cannot contain 1. Its reciprocal sum would have to be 265.
    small = [d for d in divisors if 2 <= d <= 61]
    count_61 = 0
    possible = set()
    for size in range(len(small) + 1):
        for omitted in combinations(small, size):
            if sum(omitted) == 61:
                count_61 += 1
                possible.add(sum(m // d for d in omitted))
    assert count_61 == 118
    assert 265 not in possible
    print(f"{n}: valid witness, {count_61} candidate endpoint omissions, zero matches")

    square = n * n
    lows = [1, 2, 5, 8, 9, 16, 900, 3840, 68300]
    square_witness = {v for d in lows for v in (d, square // d)}
    assert all(square % d == 0 and square // d in square_witness for d in square_witness)
    assert sum(square_witness) == 2 * square
    print(f"{square}: endpoint witness verified")


def scan(bound):
    proper = [1] * (bound + 1)
    for divisor in range(2, bound // 2 + 1):
        for multiple in range(2 * divisor, bound + 1, divisor):
            proper[multiple] += divisor
    candidates = [n for n in range(2, bound + 1) if proper[n] >= 2 * n + 1]
    endpoint_count = 0
    exceptions = []
    for n in candidates:
        endpoint_bit = 1 << (n - 1)
        mask = (endpoint_bit << 1) - 1
        values = 1
        weights = []
        for d in range(2, isqrt(n) + 1):
            if n % d:
                continue
            weight = d if d * d == n else d + n // d
            weights.append(weight)
            values |= (values << weight) & mask
            if values & endpoint_bit:
                break
        if values & endpoint_bit:
            endpoint_count += 1
            continue
        # In this case the preceding loop visited every internal orbit.
        target = 1 << (2 * n)
        mask = (target << 1) - 1
        values = 1
        for weight in weights:
            values |= (values << weight) & mask
        if values & target:
            exceptions.append(n)
    print(f"through {bound}: {len(candidates)} candidates, {endpoint_count} with endpoints")
    print("exceptions:", exceptions)
    if bound == 1_000_000:
        assert (len(candidates), endpoint_count) == (20173, 17429)
        assert exceptions == [163920, 391320, 517020]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--through", type=int)
    opts = parser.parse_args()
    verify_certificate()
    if opts.through:
        scan(opts.through)
