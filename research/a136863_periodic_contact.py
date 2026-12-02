"""Check the exact middle carries and the low-column obstructions."""

from bisect import bisect_left
from itertools import product


DIGITS = (0, 1, 4, 7)
NUMERATOR = 4700**2
DENOMINATOR = 999**2
PERIOD = 2997
WIDTH = 15


def first_failure(carry, limit=WIDTH):
    """First width for which no normalized joint low residue survives."""
    if (2142 + carry) % 10 not in DIGITS:
        return 1
    residues = [1]
    place = 10
    for width in range(2, limit + 1):
        extended = []
        for suffix in residues:
            for digit in DIGITS:
                candidate = suffix + digit * place
                if (candidate**2 // place) % 10 not in DIGITS:
                    continue
                if ((2142 * candidate + carry) // place) % 10 in DIGITS:
                    extended.append(candidate)
        if not extended:
            return width
        residues = extended
        place *= 10
    return limit + 1


def main():
    allowed = sorted(sum(d * 10**i for i, d in enumerate(digits))
                     for digits in product(DIGITS, repeat=5))
    allowed.append(100000)
    for prefix in (4, 47, 470, 4704, 47047):
        distances = []
        for digit in (0, 4, 7):
            low = 2142 * (10 * prefix + digit) % 100000
            distances.append(allowed[bisect_left(allowed, low)] - low)
        print("tangent", prefix, distances)

    small = [NUMERATOR // (10 * DENOMINATOR)]
    small.extend(NUMERATOR * 10**d // DENOMINATOR for d in range(WIDTH))
    small_failures = [first_failure(carry) for carry in small]
    print("d=-1..14", small_failures)
    assert max(small_failures) <= WIDTH

    # For d>=WIDTH, H mod 10^WIDTH is a window of the rational digits.
    # The residue before the first digit takes exactly PERIOD values.
    scale = 10**WIDTH
    remainder = NUMERATOR % DENOMINATOR
    orbit = set()
    failures = []
    for _ in range(PERIOD):
        assert remainder not in orbit
        orbit.add(remainder)
        failures.append(first_failure(scale * remainder // DENOMINATOR))
        remainder = 10 * remainder % DENOMINATOR
    assert remainder == NUMERATOR % DENOMINATOR and max(failures) == WIDTH
    survivors = [sum(failure > width for failure in failures)
                 for width in range(1, WIDTH + 1)]
    print("surviving phases at widths 1..15", survivors)

    # A shorter period match permits an additive error of at most 8.
    # All 17 errors must be tried, including subtraction across a power of 10.
    extended_width = 21
    shifts = range(-8, 9)
    small_max = max(first_failure(NUMERATOR * 10**d // DENOMINATOR + shift,
                                  extended_width)
                    for d in range(extended_width) for shift in shifts)
    assert small_max == 13
    shifted_failures = []
    remainder = NUMERATOR % DENOMINATOR
    for _ in range(PERIOD):
        base = 10**extended_width * remainder // DENOMINATOR
        shifted_failures.extend(first_failure(base + shift, extended_width)
                                for shift in shifts)
        remainder = 10 * remainder % DENOMINATOR
    assert max(shifted_failures) == extended_width
    print("shifted cases", len(shifted_failures), "small maximum", small_max)
    print("shifted survivors at 14..21",
          [sum(f > width for f in shifted_failures)
           for width in range(14, extended_width + 1)])


if __name__ == "__main__":
    main()
