"""Check the 144 rectangles of two-digit decimal prefixes using exact integer arithmetic."""

from a136863_leading import DIGITS, ceiling_allowed


def surviving_pairs():
    prefixes = [10 * first + second for first in DIGITS[1:] for second in DIGITS]
    for a in prefixes:
        a_top = 9 * a + 7
        if 81 * ceiling_allowed(a * a) > a_top**2:
            continue
        for b in prefixes:
            b_top = 9 * b + 7
            if 81 * ceiling_allowed(2 * a * b) <= 2 * a_top * b_top:
                yield a, b


def square_sum_bounds(a, b):
    a_top, b_top = 9 * a + 7, 9 * b + 7
    # Scale to the leading two digits of the longer input. The shorter square contributes at most a hundredth of its unscaled upper bound.
    return (
        (2 * a**2, (200 * a_top**2 + b_top**2) // 8100),
        (2 * a**2 + b**2, (2 * a_top**2 + b_top**2) // 81),
        (b**2, (100 * b_top**2 + 2 * a_top**2) // 8100),
    )


if __name__ == "__main__":
    pairs = list(surviving_pairs())
    assert pairs == [(10, 47), (10, 70), (10, 71), (41, 14), (41, 17)]
    for a, b in pairs:
        bounds = square_sum_bounds(a, b)
        assert all(ceiling_allowed(low) > high for low, high in bounds)
        print(a, b, bounds)
