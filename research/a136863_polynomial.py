"""Exact finite certificates for polynomials beginning with 1071 + 47017*z."""

from collections import deque
from functools import lru_cache


DIGITS = (0, 1, 4, 7)
A, B = 1071, 47017
M = 2 * A
LIMIT = 1666
J = 2 * B**2


def edges(carry):
    for digit in DIGITS:
        target, output = divmod(carry + M * digit, 10)
        if output in DIGITS:
            yield digit, target


def correcting_graph():
    backwards = [[] for _ in range(LIMIT + 1)]
    for c in range(LIMIT + 1):
        for _, target in edges(c):
            backwards[target].append(c)
    distance = {0: 0}
    todo = deque([0])
    while todo:
        target = todo.popleft()
        for c in backwards[target]:
            if c not in distance:
                distance[c] = distance[target] + 1
                todo.append(c)
    bad = set(range(LIMIT + 1)) - set(distance)
    assert bad == {238, 245, 308, 315, 938, 945, 1008, 1015}
    assert max(distance.values()) == 19

    @lru_cache(None)
    def correctable(c):
        if c <= LIMIT:
            return c not in bad
        return any(correctable(target) for _, target in edges(c))

    assert all(correctable(J + c) for c in range(LIMIT + 1))
    return len(distance), sorted(bad)


def lift(degree):
    """All coefficient vectors modulo successive powers of 10, including zeros."""
    states = [(0,) * (degree + 1)]
    scale = 1
    counts = []
    while states:
        new = []
        for old in states:
            prefix = [A % (10 * scale), B % (10 * scale)]

            def extend():
                j = len(prefix)
                if j > degree:
                    for k in range(degree + 1, 2 * degree + 1):
                        raw = sum(prefix[i] * prefix[k-i] for i in range(k-degree, degree+1))
                        if raw // scale % 10 not in DIGITS:
                            return
                    new.append(tuple(prefix))
                    return
                raw = sum(prefix[i] * prefix[j-i] for i in range(1, j))
                for digit in DIGITS:
                    value = old[j] + scale * digit
                    if (raw + 2 * prefix[0] * value) // scale % 10 in DIGITS:
                        prefix.append(value)
                        extend()
                        prefix.pop()

            extend()
        counts.append(len(new))
        states = new
        scale *= 10
    return counts


if __name__ == "__main__":
    assert A * A == 1147041 and M * B == 100710414
    assert B * B + M * 1170471 == 4717747171
    print("reachable, excluded", correcting_graph())
    assert all(tuple(edges(t)) for t in range(10))
    for n in (2, 4, 8):
        print(n, lift(n))
