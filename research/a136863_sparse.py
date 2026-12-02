"""Check all A136863 solutions with at most five nonzero decimal digits using Python 3."""

from itertools import combinations, product

ALLOWED = frozenset("0147")
NONZERO = (1, 4, 7)


def all_digits_allowed(value):
    return all(digit in ALLOWED for digit in str(value))


def representative_bound(k):
    """Bound the largest of the other k exponents when the units have exponent zero."""
    return 4 * k * 2 ** (k - 1)


def enumerate_patterns(k, bound):
    """Test normalized representatives with k+1 nonzero digits and units digit 1."""
    powers = [10**i for i in range(bound + 1)]
    witnesses = []
    terminal_count = 0

    def visit(prefix, top, remaining):
        nonlocal terminal_count
        square_digits = str(prefix * prefix)[::-1]
        first_bad = next((i for i, c in enumerate(square_digits) if c not in ALLOWED), None)
        if remaining == 0:
            terminal_count += 1
            if first_bad is None:
                witnesses.append(prefix)
            return

        # Higher input digits cannot change any square digit below this position.
        last = bound - remaining + 1
        if first_bad is not None:
            last = min(last, first_bad)
        for pos in range(top + 1, last + 1):
            old = int(square_digits[pos]) if pos < len(square_digits) else 0
            for digit in NONZERO:
                # Adding digit * 10**pos increases this square digit by 2*digit modulo 10.
                if str((old + 2 * digit) % 10) in ALLOWED:
                    visit(prefix + digit * powers[pos], pos, remaining - 1)

    visit(1, 0, k)
    return terminal_count, sorted(witnesses)


def brute_force(k, bound):
    """Check small bounds independently by enumerating positions and digits without pruning."""
    powers = [10**i for i in range(bound + 1)]
    witnesses = []
    for pos in combinations(range(1, bound + 1), k):
        for ds in product(NONZERO, repeat=k):
            x = 1 + sum(d * powers[i] for i, d in zip(pos, ds))
            if all_digits_allowed(x*x):
                witnesses.append(x)
    return sorted(witnesses)


if __name__ == "__main__":
    print("Nonzero digits | Maximum exponent bound | Final candidates | Admissible representatives")
    for k in range(1, 5):
        bound = representative_bound(k)
        count, found = enumerate_patterns(k, bound)
        if k <= 3 and found != brute_force(k, bound):
            raise RuntimeError("Direct enumeration and prefix enumeration disagree")
        print(f"{k+1:8d} | {bound:10d} | {count:10d} | {found}")
