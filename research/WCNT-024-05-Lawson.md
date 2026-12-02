# An elementary counterexample to Lawson's Question 024:05 and its relation to earlier work

Liam John Lawson posed Question 024:05 at the 2024 West Coast Number Theory Conference. Suppose that for every positive integer $n$ the numbers $a_n,a_n+2,\ldots,a_n+n$ contain no primes. Must they contain no prime powers either? The question lists $a_n+2$ and omits $a_n+1$. The construction below covers every integer from $a_n$ through $a_n+n$. [Conference problem, page 2](https://westcoastnumbertheory.org/wp-content/uploads/2025/12/problems-2024-w_cover.pdf#page=2)

## Explicit counterexample

Set $a_1=8$. For every $n\ge2$ and every positive integer $t$ let

$$
E=2+t(n+1)!,\qquad a_n=2^E-2 .
$$

For even $0\le j\le n$ the integer $a_n+j$ is even and exceeds 2. When $j$ is odd, choose a prime factor $q$ of $j+2$. Then $3\le q\le n+2$ and $q-1\mid(n+1)!$. Fermat's little theorem gives $2^E\equiv 4\pmod q$, and therefore

$$
a_n+j\equiv j+2\equiv0\pmod q .
$$

Since $E\ge 2+(n+1)!\ge n+3$, we have $q<a_n+j$. The entire interval therefore consists of composite integers. The term $a_n+2=2^E$, explicitly included in the question, is a prime power. Choosing $t=1$ throughout gives a single sequence for every $n$. For $n=1$, both 8 and 9 are composite prime powers. A small example is 62, 63, 64, 65, 66, with $64=2^6$.

## Prescribing the position of a power of two

Given $0\le r\le n$, choose $b\ge2$ with $2^b\ge r+2$ and put $M=2^b+n-r$. For every positive integer $t$, take $E=b+t(M-1)!$ and $a=2^E-r$. To each $0\le j\le n$ associate the integer $s=2^b-r+j\in[2,M]$. If $s$ is even, $a+j$ is even and exceeds 2. If $s$ is odd, take a prime $q\mid s$. Then $q-1\le M-1$, so $2^E\equiv2^b\pmod q$ and $q\mid a+j$. Since $a+j=s+2^E-2^b>s$, the prime is a proper divisor. Thus $[a,a+n]$ consists entirely of composite integers and $a+r=2^E$. Taking $r=\lfloor n/2\rfloor$ puts the power of two in the middle.

## Prior results

Maier and Rassias circulated their preprint in 2015 and published it in 2017. For each fixed $k\ge2$, their Theorem 1.1 gives infinitely many pairs of consecutive primes with gap lengths tending to infinity and with the $k$-th power of a prime in each open gap. Set $k=2$. For any $n\ge2$ choose a gap of length at least $2n+2$. Its prime square lies at distance greater than $n$ from at least one endpoint. Take $n+1$ consecutive composite numbers starting or ending at the square on that side. The square then occurs at offset 0 or $n$, both included in the question. Thus the negative answer to Lawson's question already follows from the literature. [Theorem 1.1 and its following remark](https://arxiv.org/pdf/1512.03936#page=2) · [Published article](https://www.sciencedirect.com/science/article/pii/S0022123616302245)

That theorem fixes the exponent and allows the prime base to vary with the gap. The elementary formula above fixes the prime base at 2 and permits any specified position in the interval. The remark after Theorem 1.1 explains the distinction between two-sided isolation and the guarantee proved there. A search of the conference problem, that paper, related OEIS entries and public discussions did not locate the identical explicit fixed-base construction. It uses the elementary periodicity from Fermat's little theorem. No priority is claimed, and the original question already has a negative answer. [OEIS A013603](https://oeis.org/A013603/internal) · [Related public question](https://math.stackexchange.com/questions/1050418/given-a-set-of-powers-of-two-how-close-can-we-come-to-a-prime)

The self-contained verifier below checks the small examples, Fermat congruences and every offset in its test range. Save it as `wcnt_024_05_check.py` and run it with Python. The program verifies divisors by modular exponentiation without constructing the full integer $2^E$. The proof above establishes the general result.

```python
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
```
