"""Verify the concave quadratic moment certificate for the MPS three-point interval cover using the standard library."""

from itertools import product


def weights(n):
    h = (n + 2) // 3
    offset = -int(3*h - n == 2)
    values = []
    for x in range(n):
        lane, j = divmod(x - offset, h)
        values.append((1, -2, 1)[lane] * j * (h - 1 - j))
    assert sum(values) == 0
    return values


def prime_power_groups(n, p):
    d = p
    while 3*d < n:
        if d >= 4:
            yield [(d, tuple(range(a, n, d))) for a in range(d)
                   if len(range(a, n, d)) >= 4]
        d *= p


def passes_quadratic_bound(n, p):
    f = weights(n)
    capacity = score = 0
    for rows in prime_power_groups(n, p):
        capacity += max(len(points) for _, points in rows)
        score += max(0, max(sum(f[x] for x in points) for _, points in rows))
    t = max(0, (n - capacity + 2)//3)
    return t * (t*t - 1) <= 6*score


def possible_small_case(n, p):
    options = [[(0, ())] + rows for rows in prime_power_groups(n, p)]
    for choice in product(*options):
        used = {d for d, _ in choice}
        points = [x for _, hits in choice for x in hits]
        if len(set(points)) != len(points):
            continue
        holes = set(range(n)) - set(points)
        if len(holes) % 3:
            continue
        triples = [(d, set(range(a, n, d))) for d in range(4, (n-1)//2+1)
                   if d not in used for a in range(d)
                   if len(range(a, n, d)) == 3 and set(range(a, n, d)) <= holes]
        if (len({d for d, _ in triples}) >= len(holes)//3 and
                set().union(*(points for _, points in triples)) == holes):
            return True
    return False


def prime_power_certificate():
    expected = {2: [3, 13, 25, 26], 3: [3], 5: [3]}
    for p, answer in expected.items():
        remaining = [n for n in range(3, 4096) if passes_quadratic_bound(n, p)]
        assert remaining == answer
        assert not any(possible_small_case(n, p) for n in remaining)
        print("prime", p, "after quadratic bound", remaining, "after local tests 0")


def backbones(period):
    options = [(0, ())]
    for d in range(4, period+1):
        if period % d:
            continue
        masks = [sum(1 << x for x in range(a, period, d)) for a in range(d)]
        extra = [(covered | mask, rows + ((a, d),))
                 for covered, rows in options for a, mask in enumerate(masks)
                 if not (covered & mask)]
        options.extend(extra)
    return options


def periodic_certificate(period):
    options = backbones(period)
    for covered, rows in options:
        holes = [1 - ((covered >> i) & 1) for i in range(period)]
        size = sum(holes)
        assert size > 0
        for pad in (0, 1, 2):
            offset = -int(pad == 2)
            for v in range(period):
                starts = [(offset + lane*v) % period for lane in range(3)]
                tails = [sum(holes[(s+j) % period] for j in range(v)) for s in starts]
                left = int(pad == 2) * holes[offset % period]
                right = int(pad > 0) * holes[(offset+3*v-1) % period]
                if not tails[0]-left == tails[1] == tails[2]-right:
                    continue

                def imbalance(j):
                    x, y, z = (holes[(s+j) % period] for s in starts)
                    return x - 2*y + z

                block = [imbalance(j) for j in range(period)]
                first = sum(j*w for j, w in enumerate(block))
                second = sum(j*j*w for j, w in enumerate(block))
                tail0 = sum(block[:v])
                tail1 = sum(j*w for j, w in enumerate(block[:v]))
                tail2 = sum(j*j*w for j, w in enumerate(block[:v]))
                slope = first + period*(tail0-right)
                intercept = tail1 - right*(v-1)

                def deficit(q):
                    h = q*period + v
                    second_moment = (q*second + period*q*(q-1)*first
                                     + (q*period)**2*tail0 + 2*q*period*tail1
                                     + tail2 - right*(h-1)**2)
                    t = q*size + tails[1]
                    return t*(t*t-1) - 6*second_moment

                start = max(0, ((106+pad+2)//3-v+period-1)//period)
                if slope:
                    if (-intercept) % slope:
                        continue
                    q = -intercept // slope
                    candidates = [q] if q >= start and deficit(q) <= 0 else []
                else:
                    if intercept:
                        continue
                    q = start
                    candidates = []
                    while True:
                        a, b, c = (deficit(q+j) for j in range(3))
                        if a > 0 and b > a and c-2*b+a >= 0:
                            break  # The third difference is positive, so no later index can satisfy the inequality.
                        if a <= 0:
                            candidates.append(q)
                        q += 1
                for q in candidates:
                    n = 3*(q*period+v)-pad
                    t = q*size + tails[1]
                    if not 1 <= t <= (n-1)//2-n//4:
                        continue
                    if all(len(range(a, n, d)) >= 4 for a, d in rows):
                        raise AssertionError((period, n, rows, t))
    print("period", period, "backbones", len(options), "survivors 0")


if __name__ == "__main__":
    prime_power_certificate()
    for m in range(1, 31):
        periodic_certificate(m)
