# Integers that are both near-perfect and strongly pseudoperfect

**The least example is $174592=2^9\cdot11\cdot31$.** We have $\sigma(n)=1023\cdot12\cdot32=392832$ and therefore $\sigma(n)-2n=43648=n/4$. Deleting $43648$ from the set of all proper divisors leaves a sum of $n$, which proves near-perfection.

For a second representation, delete the following seven pairs from all positive divisors.
$$
(8,21824),(22,7936),(32,5456),(62,2816),
(64,2728),(124,1408),(176,992).
$$
The two entries of each pair have product $174592$. The fourteen entries sum to $43648$. The remaining 26 positive divisors form a complement-closed set of sum $392832-43648=349184=2n$, proving strong pseudoperfection.

To verify minimality, compute $T=\sigma(m)-2m$ by a divisor sieve for each $m\le174592$. Near-perfection is equivalent to $0<T<m$ and $T\mid m$, with strict inequality ensuring that the deleted divisor is proper. Exactly 37 integers qualify. For each candidate start with the attainable deletion sum zero and process the complementary orbits one at a time. For each weight $w=d+m/d$ and each old sum $a$ also retain $a+w$, discarding sums greater than $T$. Count a fixed square root once. Induction on the number of processed orbits shows that this finds every complement-closed deletion set. Among the 37 candidates only $m=174592$ admits a deletion of sum $T$. The displayed pairs prove existence independently of the minimality computation. [Divisor sieve and certificate](./mccormack_zelinsky_examples.py)

## Two deletion conditions in a related question

Section 4 of a paper by Aryan and coauthors asserts that being both strongly pseudoperfect and 2-near perfect is equivalent to being able to remove exactly one complementary pair from all divisors and leave sum $2n$. Under the paper's definitions, $36$ is a counterexample to this equivalence. Its divisors sum to $91$. Removing $1,18$ leaves sum $72$ and establishes 2-near perfection. The complement-closed set $\{1,36,2,18,3,12\}$ also has sum $72$. A single deleted pair would have to have sum $19$ and product $36$, but the resulting discriminant $19^2-4\cdot36=217$ is not a square. The first deletion for $36$ already appears in Proposition 3 of the paper. Question 42 likewise permits the two properties to use different representations. [Section 4 and Table 2](https://math.colgate.edu/~integers/y61/y61.pdf#page=14)

## An odd example

McCormack and Zelinsky's Question 42 also has the odd example `n=173369889=3⁴·7²·11²·19²`. Its near-perfection is known. The following divisor certificate proves its strong pseudoperfection. [Question 42](https://arxiv.org/html/2312.11661v4#Thmtheorem42) · [Ren and Chen on this near-perfect number](https://doi.org/10.1017/S0004972713000178)

Multiplicativity of the divisor sum gives

```
σ(n) = 121 · 57 · 133 · 381 = 349491681,
2n = 346739778,
σ(n) − 2n = 2751903 = n/63.
```

Deleting `2751903` from all proper divisors therefore leaves sum `n`. This verifies near-perfection.

Now delete the following six pairs and the square root `13167` from all positive divisors. The last column gives each orbit sum and counts the square root once.

| Smaller divisor | Complementary divisor | Deleted sum |
|---:|---:|---:|
| 77 | 2251557 | 2251634 |
| 513 | 337953 | 338466 |
| 3267 | 53067 | 56334 |
| 5643 | 30723 | 36366 |
| 8379 | 20691 | 29070 |
| 10773 | 16093 | 26866 |
| 13167 | 13167 | 13167 |
| **Total** | | **2751903** |

The first two entries on every row have product `n`, and the listed complementary orbits are disjoint. The remaining set is closed under `d ↦ n/d` and has sum `σ(n)−2751903=2n`. It contains `1` and `n`, so the number is also extremely strongly pseudoperfect. Using two representations of the same number meets the statement and motivation of Question 42.

Tang, Ma and Feng proved that this is the only odd near-perfect number with exactly four distinct prime factors. Their paper also reviews the exclusions with fewer prime factors. The table therefore gives a classification among odd numbers with at most four distinct prime factors. Exactly `173369889` is both near-perfect and strongly pseudoperfect. [Tang, Ma and Feng](https://www.impan.pl/en/publishing-house/journals-and-series/colloquium-mathematicum/all/144/2/91454/on-near-perfect-numbers)

This example satisfies `13167²=n`, but `2751903≠13167`. Question 40, which requires deleting the square root, therefore imposes a separate condition. Question 21 asks for power closure for an arbitrary strongly pseudoperfect base. For this particular base Wang and Zelinsky's Theorem 5 already applies. [Theorem on powers](https://arxiv.org/html/2609.36068v3#Thmtheorem5)

The following standard-library code enumerates all 135 divisors from the factorization and directly checks both representations.

```python
from itertools import product

n = 173369889
divisors = {3**a * 7**b * 11**c * 19**d
            for a, b, c, d in product(range(5), range(3), range(3), range(3))}
assert len(divisors) == 135 and max(divisors) == n
abundance = sum(divisors) - 2*n
assert abundance == 2751903 and n == 63*abundance
assert sum(divisors - {n, abundance}) == n

lower = {77, 513, 3267, 5643, 8379, 10773, 13167}
assert lower <= divisors
removed = lower | {n//d for d in lower}
assert len(removed) == 13 and sum(removed) == abundance
kept = divisors - removed
assert {n//d for d in kept} == kept and sum(kept) == 2*n
```

A search by question and by integer on December 2, 2026 found that Wang and Zelinsky record the near-perfection of this number. The passage reporting it does not give the strong representation above. The table is an independent certificate, with no claim to priority. [Wang and Zelinsky's introduction](https://arxiv.org/html/2609.36068v3#S1)
