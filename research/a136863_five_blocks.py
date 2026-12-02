"""Exact exponent, decimal valuation, and precision certificates for five blocks."""

from itertools import combinations, combinations_with_replacement, product
from math import gcd


DIGITS = (0, 1, 4, 7)
PAIRS = tuple(combinations_with_replacement(range(5), 2))


def determinant(matrix):
    if not matrix:
        return 1
    return sum((-1)**i * entry * determinant([row[:i] + row[i+1:] for row in matrix[1:]])
               for i, entry in enumerate(matrix[0]))


def rigid_supports():
    rows = []
    for a, b in PAIRS:
        for c, d in PAIRS:
            if a < c <= d < b:
                rows.append(tuple((i == a) + (i == b) - (i == c) - (i == d)
                                  for i in range(1, 5)))
    supports = set()
    for matrix in combinations(rows, 3):
        kernel = [(-1)**i * determinant([row[:i] + row[i+1:] for row in matrix])
                  for i in range(4)]
        if kernel[0] < 0:
            kernel = [-x for x in kernel]
        if 0 < kernel[0] < kernel[1] < kernel[2] < kernel[3]:
            common = gcd(*kernel)
            supports.add((0,) + tuple(x // common for x in kernel))
    return sorted(supports)


def feasible(inequalities):
    """Fourier-Motzkin for exact integer rows a.x >= b over the reals."""
    system = set(inequalities)
    for _ in range(3):
        positive = [r for r in system if r[0] > 0]
        negative = [r for r in system if r[0] < 0]
        projected = {r[1:] for r in system if r[0] == 0}
        for p in positive:
            for n in negative:
                row = tuple(-n[0]*x + p[0]*y for x, y in zip(p[1:], n[1:]))
                common = gcd(*row) or 1
                projected.add(tuple(x // common for x in row))
        system = projected
    return all(r[0] <= 0 for r in system)


def valuation_patterns(support, middle):
    digits = (1, 7, middle, 7, 1)
    groups = {}
    for i, j in PAIRS:
        groups.setdefault(support[i] + support[j], []).append((i, j))
    weights = {(i, j): tuple((k == i) + (k == j) for k in (1, 2, 3)) for i, j in PAIRS}
    leaves = [((), ())]
    for column, pairs in sorted(groups.items()):
        new = []
        for size in range(1, len(pairs) + 1):
            for chosen in combinations(pairs, size):
                total = sum(digits[i] * digits[j] * (1 + (i != j)) for i, j in chosen)
                if total % 10 not in DIGITS:
                    continue
                conditions = []
                reference = weights[chosen[0]]
                for pair in pairs:
                    diff = tuple(x - y for x, y in zip(weights[pair], reference))
                    if pair in chosen:
                        conditions.extend((diff + (0,), tuple(-x for x in diff) + (0,)))
                    else:
                        conditions.append(diff + (1,))
                for existing, pattern in leaves:
                    extended = existing + tuple(conditions)
                    if feasible(extended):
                        next_part = ((column, chosen),) if len(pairs) > 1 else ()
                        new.append((extended, pattern + next_part))
        leaves = new
    return [pattern for _, pattern in leaves]


def endpoint_lifts(left, right, gap):
    scale_gap = 10**gap
    states = [(7, 1, 7)]
    counts = []
    for scale in (10, 100):
        new = []
        for old in states:
            for digits in product(DIGITS, repeat=3):
                b, c, d = [v + scale*t for v, t in zip(old, digits)]
                terms = (
                    2*left*b, b*b + 2*left*c,
                    2*b*c + 2*scale_gap*left*d,
                    c*c + 2*scale_gap*b*d + 2*scale_gap**2*left*right,
                    2*c*d + 2*scale_gap*right*b, d*d + 2*c*right, 2*right*d,
                )
                if all(q // scale % 10 in DIGITS for q in terms):
                    new.append((b, c, d))
        states = new
        counts.append(len(states))
    return counts


def general_lifts(gap):
    t = 10**gap
    states = [(1, 7, 1, 7, 1)]
    result = []
    for scale in (10, 100):
        new = []
        for old in states:
            for digits in product(DIGITS, repeat=5):
                a, b, c, d, e = [v + scale*x for v, x in zip(old, digits)]
                coefficients = (
                    a*a, 2*a*b, b*b + 2*a*c, 2*b*c + 2*t*a*d,
                    c*c + 2*t*b*d + 2*t*t*a*e,
                    2*c*d + 2*t*b*e, d*d + 2*c*e, 2*d*e, e*e,
                )
                if all(q // scale % 10 in DIGITS for q in coefficients):
                    new.append((a, b, c, d, e))
        result.append(new)
        states = new
    return result


if __name__ == "__main__":
    supports = rigid_supports()
    assert len(supports) == 20
    survivors = []
    for s in supports:
        if 2*s[1] not in s or 2*s[3]-s[4] not in s:
            continue
        for middle in (1, 4, 7):
            survivors.extend((s, middle, p) for p in valuation_patterns(s, middle))
    assert len(survivors) == 1
    print("supports", len(supports), "surviving pattern", survivors[0])
    for a, e, gap in product((1, 1071), (1, 1071), (1, 2, 3)):
        counts = endpoint_lifts(a, e, gap)
        assert counts[-1] == 0
        print("endpoints, gap, counts", a, e, gap, counts)
    for gap in (1, 2, 3):
        result = general_lifts(gap)
        assert result[-1] == ([(771, 417, 771, 417, 771)] if gap == 3 else [])
        print("arbitrary endpoints, gap, residues", gap, result)
