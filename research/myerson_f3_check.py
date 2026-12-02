"""Exhaust order-four semimagic squares modulo three using the Python standard library."""

from itertools import permutations, product


def encode(digits):
    value = 0
    for digit in digits:
        value = 3 * value + digit
    return value


def check_order_four():
    # The first nine digits encode the top-left 3x3 block and the last encodes the common row and column sum. Splitting into halves allows reuse of the addition table.
    halves = list(product(range(3), repeat=5))
    half_base = len(halves)
    addition = [
        [encode((x + y) % 3 for x, y in zip(a, b)) for b in halves]
        for a in halves
    ]
    steps = []
    for permutation in permutations(range(4)):
        corner = [int(permutation[i] == j) for i in range(3) for j in range(3)]
        for sign in (1, -1):
            code = encode(sign * x % 3 for x in corner + [1])
            steps.append(divmod(code, half_base))
    assert len(set(steps)) == 48

    seen = {0}
    frontier = {0}
    counts = [1]
    while frontier:
        next_frontier = set()
        for code in frontier:
            head, tail = divmod(code, half_base)
            add_head, add_tail = addition[head], addition[tail]
            for delta_head, delta_tail in steps:
                neighbor = half_base * add_head[delta_head] + add_tail[delta_tail]
                if neighbor not in seen:
                    next_frontier.add(neighbor)
        if next_frontier:
            counts.append(len(next_frontier))
        seen.update(next_frontier)
        frontier = next_frontier
    assert len(seen) == 3**10 and len(counts) - 1 <= 6
    return counts


if __name__ == "__main__":
    counts = check_order_four()
    print("layers =", counts)
    print("states =", sum(counts), "diameter =", len(counts) - 1)
