"""Check concrete instances of the elementary construction for WCNT 024:05."""

from math import factorial, isqrt


def smallest_prime_factor(value):
    for factor in range(2, isqrt(value) + 1):
        if value % factor == 0:
            return factor
    return value


def check_interval(n, offset, seed_exponent, multiple):
    seed_power = 1 << seed_exponent
    assert 0 <= offset <= n and seed_power - offset >= 2
    largest_seed = seed_power - offset + n
    exponent = seed_exponent + multiple * factorial(largest_seed - 1)
    assert exponent > seed_exponent
    for j in range(n + 1):
        seed = seed_power - offset + j
        divisor = smallest_prime_factor(seed)
        assert 2 <= divisor <= seed
        assert (pow(2, exponent, divisor) - offset + j) % divisor == 0
        # Actual entry = seed + (2**exponent - seed_power), strictly above seed.
        if exponent <= 1000:
            entry = (1 << exponent) - offset + j
            assert divisor < entry and entry % divisor == 0
    return n + 1


def main():
    assert [smallest_prime_factor(x) for x in range(62, 67)] == [2, 3, 2, 5, 2]
    assert 8 == 2**3 and 9 == 3**2
    count = 0
    for n in range(1, 51):
        for offset in range(n + 1):
            seed_exponent = max(2, (offset + 1).bit_length())
            for multiple in (1, 2, 5):
                count += check_interval(n, offset, seed_exponent, multiple)
    print(f"Verified {count} proper divisors for all offsets 0..n, 1 <= n <= 50.")


if __name__ == "__main__":
    main()
