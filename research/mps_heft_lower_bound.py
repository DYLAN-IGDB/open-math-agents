"""Exact rational certificate for Myerson's lower-heft question. Python 3."""

from fractions import Fraction as F


HALF = (0, 159, 315, 493, 720, 981, 1239, 1498, 1657, 1817, 1858)
HEIGHT = HALF + HALF[-2::-1]
WIDTH = len(HEIGHT) - 1
SCALE = 1000
CUTOFF = F(WIDTH, 9)


def height(t):
    if not 0 <= t < WIDTH:
        return 0
    i = int(t)
    return HEIGHT[i] + (t - i) * (HEIGHT[i + 1] - HEIGHT[i])


def anchor_sum(i, d):
    return sum(height(i + k * d) for k in range(-9, 10))


def maximum_at_anchor(i):
    end = max(i, WIDTH - i)  # A second grid point must lie in [0, WIDTH].
    cuts = {CUTOFF, F(end)}
    for k in range(1, 10):
        for j in range(WIDTH + 1):
            d = F(abs(j - i), k)
            if CUTOFF < d < end:
                cuts.add(d)
    cuts = sorted(cuts)
    sums = [anchor_sum(i, d) for d in cuts]
    best = max(d * value for d, value in zip(cuts, sums))
    for a, b, va, vb in zip(cuts, cuts[1:], sums, sums[1:]):
        slope = (vb - va) / (b - a)
        if slope < 0:
            intercept = va - a * slope
            vertex = -intercept / (2 * slope)
            if a < vertex < b:
                best = max(best, vertex * (intercept + slope * vertex))
    return best / (WIDTH * SCALE)


def main():
    area = F(sum(HEIGHT), WIDTH * SCALE)
    slopes = [0] + [WIDTH * (b - a) for a, b in zip(HEIGHT, HEIGHT[1:])] + [0]
    upward_jumps = F(sum(max(0, b - a) for a, b in zip(slopes, slopes[1:])), SCALE)
    small_bound = area + upward_jumps / (8 * 9**2)
    print('integral, upward slope variation, small-step bound:', area, upward_jumps, small_bound)
    assert area == F(613, 625) and area > F(49, 50) and small_bound <= 1
    bounds = [maximum_at_anchor(i) for i in range(WIDTH // 2 + 1)]
    for i, bound in enumerate(bounds):
        print(i, bound)
    bound = max(small_bound, *bounds)
    assert bound == F(18156121, 18160000)
    assert area / bound == F(17811328, 18156121)
    print('heft is at least', area / bound)


if __name__ == '__main__':
    main()
