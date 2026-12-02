"""Simultaneous decimal-prefix certificate for x=1071+10**e*w."""

from argparse import ArgumentParser
from fractions import Fraction


DIGITS = (0, 1, 4, 7)
CARRY_LAST = {1, 2, 5, 8}
MULTIPLIER = 2142


def next_allowed(value):
    """Least nonnegative integer >= value with all digits allowed."""
    if value < 0:
        return 0
    digits = [int(ch) for ch in str(value)]
    for i, old in enumerate(digits):
        if old in DIGITS:
            continue
        for j in range(i, -1, -1):
            for digit in DIGITS:
                if digit > digits[j]:
                    prefix = digits[:j] + [digit] + [0] * (len(digits) - j - 1)
                    return int("".join(str(t) for t in prefix))
        return 10 ** len(digits)
    return value


def survives(top, prefix, scale):
    whole_prefix = top * scale + prefix
    low_square = whole_prefix**2 // scale
    high_square = ((9 * whole_prefix + 7) ** 2 + 81 * MULTIPLIER * (top + 1)) // (81 * scale)
    if next_allowed(low_square) > high_square:
        return False
    low_product = MULTIPLIER * whole_prefix
    high_product = low_product + 7 * MULTIPLIER // 9
    for carry in range(low_product // scale, high_product // scale + 1):
        if carry % 10 not in CARRY_LAST:
            continue
        low = max(0, low_product - carry * scale)
        high = min(scale - 1, high_product - carry * scale)
        if next_allowed(low) <= high:
            return True
    return False


def check(top, depth_limit):
    prefixes = [0]
    scale = 1
    counts = []
    hits = []
    for depth in range(1, depth_limit + 1):
        scale *= 10
        new = []
        for old in prefixes:
            for digit in DIGITS:
                p = 10 * old + digit
                if top == 1 and depth == 4 and p == 0:
                    # If the next nonzero digit comes after four zero places,
                    # the high-prefix lemma makes it 7. Its product with 2142
                    # is less than 1 and has a forbidden significant digit.
                    continue
                if not survives(top, p, scale):
                    continue
                new.append(p)
                if depth >= 7 and digit == 7:
                    w = top * scale + p
                    actual = (1071 + scale * w) ** 2
                    if next_allowed(actual) == actual:
                        hits.append((depth, w))
        prefixes = new
        counts.append(len(prefixes))
        if not prefixes:
            break
    return counts, hits, prefixes


def backwards(top_digit):
    graph = {}
    todo = [0]
    while todo:
        carry = todo.pop()
        if carry in graph:
            continue
        graph[carry] = []
        for digit in DIGITS:
            target, output = divmod(MULTIPLIER * digit + carry, 10)
            if output in DIGITS:
                graph[carry].append((digit, target))
                todo.append(target)
    assert len(graph) == 136
    reachable = {c for c in graph if (MULTIPLIER * top_digit + c) % 10 in CARRY_LAST}
    counts = [len(reachable)]
    for _ in range(9):
        reachable = {c for c, edges in graph.items()
                     if any(d in (0, 7) and t in reachable for d, t in edges)}
        counts.append(len(reachable))
    return counts


def fractional_interval(low, high, scale, last_digits):
    """Allow any integer part in last_digits and test its fractional prefix."""
    for whole in range(low // scale, high // scale + 1):
        if whole % 10 in last_digits:
            start = max(0, low - whole * scale)
            end = min(scale - 1, high - whole * scale)
            if next_allowed(start) <= end:
                return True
    return False


def relative_gap(delta, seven_digits):
    # y=(10^j+7)*10^h+z, j>=16, delta=j-h<=11. Test
    # {2142*z} and {2*z+49/10^delta+error} by a uniform upper bound.
    min_e = 7 if seven_digits else 8
    error = Fraction(15, 10**16) + Fraction(2143, 10**(2 * min_e))
    offset = Fraction(49, 10**delta)
    prefixes = [0]
    scale = 1
    counts = []
    for depth in range(1, 16):
        scale *= 10
        new = []
        digits = (0,) if seven_digits and depth > 7 else DIGITS
        for old in prefixes:
            for digit in digits:
                p = old * 10 + digit
                low = MULTIPLIER * p
                if not fractional_interval(low, low + 1666, scale, CARRY_LAST):
                    continue
                base = 2 * p + scale * offset
                end = base + Fraction(14, 9) + scale * error
                if fractional_interval(base.__floor__(), end.__floor__(), scale, range(10)):
                    new.append(p)
        prefixes = new
        counts.append(len(prefixes))
        if not prefixes:
            break
    return counts, prefixes


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("top", type=int, nargs="*", default=[0, 1, 4, 7])
    parser.add_argument("--depth", type=int, default=32)
    parser.add_argument("--certificate", action="store_true")
    options = parser.parse_args()
    if options.certificate:
        tops = {10 * a + b for a in DIGITS for b in DIGITS}
        tops.update(10**h for h in range(10))
        for top in sorted(tops):
            counts, hits, survivors = check(top, 16)
            assert not hits and not survivors
            print(top, len(counts), sum(counts))
        for top_digit in (0, 7):
            counts = backwards(top_digit)
            assert counts[-1] == 0
            print("backwards", top_digit, counts)
        case_count = retained = max_depth = 0
        for j in range(2, 16):
            for h in range(j + 1):
                counts, hits, survivors = check((10**j + 7) * 10**h, 20)
                assert not hits and not survivors
                case_count += 1
                retained += sum(counts)
                max_depth = max(max_depth, len(counts))
        print("two nonzero digits, j < 16:", case_count, retained, max_depth)
        for seven_digits in (True, False):
            depths = []
            for delta in range(12):
                counts, survivors = relative_gap(delta, seven_digits)
                assert not survivors
                depths.append(len(counts))
            print("relative gaps, e=7" if seven_digits else "relative gaps, e>=8", depths)
    else:
        for top in options.top:
            counts, hits, survivors = check(top, options.depth)
            print(top, counts, hits, survivors[:10])
