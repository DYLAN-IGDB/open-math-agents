"""Verify powers of three strongly pseudoperfect numbers using standard-library integer arithmetic.

Each d in the JSON data denotes the pair {d, N//d}. A square root is counted once.
The internal pairs sum to N-1. Adding the endpoints {1,N} brings the sum to 2N.

For fixed n, let E consist of the exponents k for which n^k has a representation containing both endpoints.
Wang and Zelinsky prove that E is closed under positive integer multiples (Theorem 5)
and contains 2a+b whenever it contains a and b (Theorem 12). Thus 2, 3 and 5 suffice.
Exponent 2 gives all positive even exponents. The certificates cover the odd exponents 3 and 5.
For each odd k >= 7, add 4 to k-4 using 2*2+(k-4)=k. Starting from either 3 or 5
and repeatedly adding 4 therefore covers all odd exponents greater than 1.
Paper: https://arxiv.org/html/2609.36068v3

There is also a direct construction. Let S and T be endpoint-containing representations
of a and b, respectively, with a,b > 1. Take the union of S without a, a times T without
its two endpoints, and ab times S without 1. Their ranges are disjoint. The first and last
sets complement each other and the middle set is self-complementary. The sum is
a+(ab-a)+ab(2a-1)=2a^2*b, giving an endpoint-containing representation of a^2*b.
For a^2, use S without a and a times S without 1. The exponent-2 certificate thus gives
exponent 4, after which repeated additions of 4 from 2, 3, 4 and 5 suffice.
"""

from json import loads
from math import isqrt
from pathlib import Path


BASES = (163920, 391320, 517020)
EXPONENTS = (2, 3, 5)
DATA = Path(__file__).with_name("strong_powers_certificates.json")


def check_base(n):
    """Use exact subset sums of internal pairs to verify that the base is strongly but not extremely strongly pseudoperfect."""
    reachable = 1
    for d in range(2, isqrt(n) + 1):
        if n % d == 0:
            weight = d if d * d == n else d + n // d
            reachable |= reachable << weight
    strong_without_endpoints = (reachable >> (2 * n)) & 1
    strong_with_endpoints = (reachable >> (n - 1)) & 1
    if not strong_without_endpoints or strong_with_endpoints:
        raise ValueError(f"Base {n} does not have the claimed representation properties")


def check_certificate(n, k, representatives):
    value = n ** k
    selected = {1, value}
    for d in representatives:
        if type(d) is not int or d < 2 or d * d > value or value % d:
            raise ValueError(f"{n}^{k} has an invalid internal divisor representative {d}.")
        pair = {d, value // d}
        if not selected.isdisjoint(pair):
            raise ValueError(f"{n}^{k} has a repeated divisor pair {pair}.")
        selected.update(pair)
    if sum(selected) != 2 * value:
        raise ValueError(f"{n}^{k} has an incorrect certificate sum")
    return len(representatives), len(selected), sum(selected)


def main():
    data = loads(DATA.read_text(encoding="utf-8"))
    if set(data) != {str(n) for n in BASES}:
        raise ValueError("The certificate contains an incomplete set of bases")
    for n in BASES:
        check_base(n)
        print(f"{n} is strongly pseudoperfect and every representation omits the endpoints")
        blocks = data[str(n)]
        if set(blocks) != {str(k) for k in EXPONENTS}:
            raise ValueError(f"Base {n} is missing an exponent")
        for k in EXPONENTS:
            pairs, count, total = check_certificate(n, k, blocks[str(k)])
            print(f"  Exponent {k}, {pairs} internal representatives, {count} selected divisors, sum {total}")


if __name__ == "__main__":
    main()

