"""Signed event / carry certificates for independently moving decimal seams."""

from functools import cache
from itertools import combinations
from math import gcd


BLOCK_WIDTH = 11
BASE = 10**BLOCK_WIDTH
DEN = (BASE - 1)**2
D = set("0147")
ZERO = (0, 0, 0, 0, 0)


def add(x, y):
    return tuple(a+b for a, b in zip(x, y))


def sub(x, y):
    return tuple(a-b for a, b in zip(x, y))


def with_constant(x, value):
    return (*x[:-1], x[-1] + value)


def canonical(conditions):
    rows = set()
    for row in conditions:
        common = gcd(*row) or 1
        row = tuple(x//common for x in row)
        if any(row[:-1]) or row[-1] < 0:
            rows.add(row)
    return tuple(sorted(rows))


@cache
def feasible(rows):
    # Fourier--Motzkin over Q. Passing this relaxed filter is only necessary.
    while rows and len(rows[0]) > 1:
        plus = [r for r in rows if r[0] > 0]
        minus = [r for r in rows if r[0] < 0]
        nxt = [r[1:] for r in rows if r[0] == 0]
        for p in plus:
            for n in minus:
                nxt.append(tuple(-n[0]*i+p[0]*j for i, j in zip(p[1:], n[1:])))
        rows = canonical(nxt)
        if any(not any(r[:-1]) and r[-1] < 0 for r in rows):
            return False
    return all(r[-1] >= 0 for r in rows)


@cache
def step(carry):
    digit = carry % BASE                    # DEN == 1 mod BASE
    if set(str(digit)) <= D:
        return (carry - DEN * digit) // BASE
    return None


@cache
def runs(carry):
    # Each result (count, period, result) denotes a singleton if period==0,
    # otherwise every count + period*t. The certificate only needs period 1.
    seen = {}
    chain = []
    while carry is not None and carry not in seen:
        seen[carry] = len(chain)
        chain.append(carry)
        carry = step(carry)
    if carry is None:
        return tuple((i, 0, c) for i, c in enumerate(chain))
    first = seen[carry]
    period = len(chain) - first
    assert period == 1, ("nonconstant cycle", period)
    return tuple((i, 0 if i < first else period, c) for i, c in enumerate(chain))


def prove(low_residue, high_residue, first_word=47017, second_word=4717447):
    factor = 10**low_residue
    polys = [
        (ZERO, 1071*(BASE-1)),
        ((1, 0, 0, 0, 0), -first_word*factor),
        ((1, 0, 1, 0, 0), (first_word-second_word)*factor),
        ((1, 0, 1, 1, 0), second_word*factor),
        ((1, 1, 1, 1, 0), 1071*(BASE-1)*factor*10**high_residue),
    ]
    square = {}
    for i, (p, a) in enumerate(polys):
        for j in range(i, len(polys)):
            r, b = polys[j]
            key = add(p, r)
            square[key] = square.get(key, 0) + (1 if i == j else 2)*a*b
    events = tuple(sorted(event for event, coefficient in square.items() if coefficient))
    initial = canonical([(1, 0, 0, 0, -(low_residue < 7)), (0, 1, 0, 0, 0),
                         (0, 0, 1, 0, 0), (0, 0, 0, 1, 0)])
    counters = [0, 0]
    successes = []

    def visit(previous, carry, remaining, constraints):
        counters[0] += 1
        if not remaining:
            if any(c == 0 for _, _, c in runs(carry)):
                successes.append(constraints)
            return
        possible = []
        for i, event in enumerate(remaining):
            smaller = [sub(other, event) for other in remaining]
            if feasible(canonical((*constraints, *smaller))):
                possible.append(i)
        for size in range(1, len(possible)+1):
            for equal in combinations(possible, size):
                first = remaining[equal[0]]
                constraints1 = list(constraints)
                for i, other in enumerate(remaining):
                    diff = sub(other, first)
                    if i in equal:
                        constraints1.extend((diff, sub(first, other)))
                    else:
                        constraints1.append(with_constant(diff, -1))
                c1 = canonical(constraints1)
                if not feasible(c1):
                    continue
                gap = with_constant(sub(first, previous), -1)
                rest = tuple(t for i, t in enumerate(remaining) if i not in equal)
                incoming = sum(square[remaining[i]] for i in equal)
                for count, period, before in runs(carry):
                    diff = with_constant(gap, -count)
                    c2 = canonical((*c1, diff) if period else (*c1, diff, sub(ZERO, diff)))
                    if not feasible(c2):
                        continue
                    after = step(before + incoming)
                    if after is not None:
                        counters[1] += 1
                        visit(first, after, rest, c2)

    visit((0, 0, 0, 0, -1), 0, events, initial)
    return counters, successes


def admissible_words():
    states = [(0, 0)]
    words = set()
    for i in range(BLOCK_WIDTH):
        new = []
        for prefix, carry in states:
            for digit in (0, 1, 4, 7):
                if i == 0 and digit != 7:
                    continue
                after, output = divmod(2142*digit + carry, 10)
                if str(output) not in D:
                    continue
                word = prefix + digit*10**i
                new.append((word, after))
                if not after:
                    words.add(word)
        states = new
    return sorted(words)


def window_certificate():
    product_words = [str(2142*w) for w in (47017, 4717447)]
    cap = str(2142*1071)
    square_endings = (8289, 7809)
    for width in range(1, 5):
        windows = set()
        for low in product_words:
            for high in [*product_words, cap]:
                for gap in range(width+1):
                    text = "0"*width + high + "0"*gap + low
                    windows.update(text[i:i+width] for i in range(len(text)-width+1))
        matches = []
        for ending in square_endings:
            matches.append(sorted(w for w in windows
                                  if set(str((ending+int(w)) % 10**width)) <= D))
        print("width / windows / matches", width, len(windows), matches)
    assert matches == [[], []]

    for root, width, expected in [(447, 3, [1, 1, 0]),
                                  (47017, 9, [1, 1, 3, 1, 4, 8, 20, 20, 0])]:
        carries = [0]
        counts = []
        for pos in range(width):
            decimal = root**2 // 10**pos % 10
            carries = [(c+decimal+d)//10 for c in carries for d in (0, 1, 4, 7)
                       if str((c+decimal+d)%10) in D]
            counts.append(len(carries))
        assert counts == expected


def arbitrary_middle_certificate():
    cap = 2294082
    for root, width in ((7447, 4), (47017, 9)):
        positions = {}
        for delta in range(-width, len(str(cap))+1):
            prefixes = [0]
            for i in range(width):
                pos = delta+i
                digits = (0, 1, 4, 7) if pos < 0 else (cap//10**pos % 10,)
                scale = 10**i
                prefixes = [p+d*scale for p in prefixes for d in digits
                            if str(((root**2+p)//scale+d)%10) in D]
            if prefixes:
                positions[delta] = prefixes
        if root == 7447:
            assert not positions
            continue
        assert list(positions) == [-8] and len(positions[-8]) == 20
        top_digits = sorted(t % 10**8 for t in positions[-8])
        examined = set()
        for top in top_digits:
            lower = 10**4*top//2142
            upper = 10**4*(top+1)//2142
            examined.update(range(lower, upper+1))
        assert not any(set(str(i)) <= D for i in examined)
        print("surviving cap alignment / top blocks / normalized prefixes",
              -8, len(top_digits), len(examined))

    # If e >= j the additive constant is known without reading either end of G.
    for delta in range(8):
        addend = cap // 10**delta
        states = [(0, 0)]
        for i in range(5):
            scale = 10**i
            output = []
            for prefix, carry in states:
                for digit in ((7,) if i == 0 else (0, 1, 4, 7)):
                    after, low = divmod(2142*digit+carry, 10)
                    root = prefix+digit*scale
                    if str(low) in D and str((root*root+addend)//scale % 10) in D:
                        output.append((root, after))
            states = output
        assert not states


if __name__ == "__main__":
    window_certificate()
    arbitrary_middle_certificate()
    words = admissible_words()
    assert words == [47017, 4717447]
    for first in words:
        for second in words:
            total = [0, 0]
            survivors = []
            for low in range(BLOCK_WIDTH):
                for high in range(BLOCK_WIDTH):
                    counts, solutions = prove(low, high, first, second)
                    total = [a+b for a, b in zip(total, counts)]
                    survivors.extend(solutions)
            print(first, second, "nodes / legal transitions", total, "accepted", len(survivors))
            assert not survivors
