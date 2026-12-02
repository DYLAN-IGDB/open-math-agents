"""Exhaust decimal prefixes starting with 4 under a nonzero-digit budget."""

import argparse
import re
from collections import Counter


DIGITS = (0, 1, 4, 7)
FORBIDDEN = re.compile("[235689]")
NEXT = {"0": "1", "1": "4", "2": "4", "3": "4",
        "4": "7", "5": "7", "6": "7"}


def ceiling_allowed(value):
    """Return the smallest integer >= value with all digits in DIGITS."""
    digits = str(value)
    match = FORBIDDEN.search(digits)
    if match is None:
        return value
    i = match.start()
    while i >= 0 and digits[i] not in NEXT:
        i -= 1
    if i < 0:
        return 10 ** len(digits)
    return int(digits[:i] + NEXT[digits[i]] + "0" * (len(digits) - i - 1))


def search(limit):
    if limit < 1:
        raise ValueError("the digit budget must be positive")
    stack = [(4, 1, 1)]
    surviving = Counter()
    examined = 0
    while stack:
        prefix, length, spent = stack.pop()
        examined += 1
        square = prefix * prefix
        lower = ceiling_allowed(square)
        if lower == square:
            # Any solution with trailing zeroes has an earlier solution ancestor.
            print("solution", prefix, square, flush=True)
            return
        if spent == limit or 81 * lower > (9 * prefix + 7) ** 2:
            continue
        surviving[length] += 1
        for digit in reversed(DIGITS):
            stack.append((10 * prefix + digit, length + 1, spent + (digit != 0)))
    print(f"budget={limit} examined={examined} surviving={sum(surviving.values())}"
          f" max_length={max(surviving, default=0)}")
    print("surviving_by_length=" + ",".join(
        str(surviving[i]) for i in range(1, max(surviving, default=0) + 2)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("budget", type=int)
    search(parser.parse_args().budget)
