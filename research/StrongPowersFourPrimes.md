# Positive powers of strongly pseudoperfect numbers with at most four distinct prime factors

**Theorem.** Let n be strongly pseudoperfect with at most four distinct prime factors. Then `n^k` is strongly pseudoperfect for every integer `k≥1`. The case of at most three primes has a hand proof using ten replacement identities. We prove the case of exactly four distinct primes. [Three-prime proof](./StrongPowersThreePrimes.md) · [Wang and Zelinsky's Question 21](https://arxiv.org/html/2609.36068v3#Thmtheorem21)

Write `h(n)=σ(n)/n` and choose a complement-closed divisor set S of sum `2n`. If it contains `1,n`, apply Theorem 5 of the original paper. Assume that S omits both endpoints, giving `h(n)≥3+1/n`. Write `A={d∈S:d²<n}`. Put `g(q)=q+1/q` for `q>1`, with `g(1)=1`. The preceding proof shows that it suffices to take a set R of one or two distinct integers in A and find distinct nonintegral ratios `q>1`, optionally also including `1`, such that

```
Σ_(d∈R) g(d) − Σ_(q∈Q) g(q) = 2,
```

where the numerator and denominator of each reduced q divide n, and all d and q are less than `√n`. Such a replacement gives strong representations of every power. It removes a net weight `2n` from the middle of `n²`, after which the middle divisors are scaled by `1,n,…,n^(k−2)`. The replacement lemma covers the construction and the square-root convention. [Replacement lemma](./StrongPowersThreePrimes.md)

## A finite local lower bound

Choose `L|n` and an integer `D≥2`, initially assuming `n>(2D)²`. The candidate integers are `2≤d≤D` with `d|L`. The possible new ratios are 1 and all `q=a/b>1` with `b>1` and coprime `a,b|L`. Then `ab|L`. Working in integers by scaling by L, each new ratio has weight `L·g(q)`. Using each weight at most once, the program tests which single d or pair of distinct d have total weight minus `2L` representable as a sum of new weights. Every selected q automatically satisfies `q≤g(q)≤Σ g(Q)≤2(D+1/D)−2<2D`, so it lies in the required middle interval.

If all replacements fail, each individually replaceable d is absent from A. Every remaining replaceable pair has at least one member absent from A. Form a graph with these pairs as edges and vertex d of weight `1/d`. Define the lower bound `B(L,D)` by summing the weights of all individually replaceable vertices, removing them, and taking a minimum-weight vertex cover in the residual graph. Every counted d is less than `√n`, so its complement `n/d` is a distinct omitted divisor in addition to the endpoints `1,n`. Consequently

```
Failure of every replacement  ⇒  h(n) ≥ 3 + 1/n + B(L,D).
```

Given an upper bound `h(n)≤H`, the inequality `B(L,D)≥H−3` forces a replacement. For each graph edge the verifier reconstructs Q, independently checks the identity in rational arithmetic and checks numerator and denominator divisibility. It computes B twice, using minimum vertex cover and maximum independent set recurrences.

## Reduction to four-prime supports

For odd n we have `h(n)<(3/2)(5/4)(7/6)(11/10)<3`, an impossibility. Thus 2 divides n.

1. **Suppose 3 does not divide n.** If either 5 or 7 is absent, `h(n)≤2(5/4)(11/10)(13/12)<3`. Otherwise the support is `{2,5,7,r}`. Since `h(n)<(35/12)r/(r−1)`, we must have `7<r<36`, leaving seven choices.
2. **Suppose 3 divides n.** Write the support as `{2,3,q,r}` with `5≤q<r`. When `q≥53` we have `h(n)<3(53/52)²<3+1/8`. If the exponent of 2 were at most 2, also `h(n)<(7/4)(3/2)(53/52)²<3`. Hence `24|n`. The original representation must select `8`, since omission of `8,n/8` as well would imply `h(n)>3+1/8`. Here `n≥8·3·53·59>8²`, so the `R={8}` replacement in the three-prime proof applies.
3. **Assume `q≤47`.** There are 13 possibilities for q. Split the cases `q<r≤97` directly. For primes `r≥101` the contribution to h is at most `101/100`, and L uses only the first three primes. This treats the entire infinite tail for each q at once.

In each group order the primes as `p₁,p₂,p₃,p₄`. Truncate at `eᵢ=min(v_(pᵢ)(n),cᵢ)`, taking `c=(4,3,1,1)`. These twelve exponent cases cover arbitrarily large exponents. When `eᵢ<cᵢ` use the exact factor `Σ_(j=0)^eᵢ pᵢ^(−j)` for that prime. At equality use the upper bound `pᵢ/(pᵢ−1)`. Call the product H. On the infinite tail take `101/100` for the fourth factor without using 101 as a known divisor.

Put `Tᵢ=pᵢ^eᵢ`. On finite supports try `L=T₁T₂T₃,T₁T₂T₄,T₁T₃T₄,T₁T₂T₃T₄` in order, and on the infinite tail use only the first. Start with `D=24` and use `D=28` for the final case. All upper bounds, omitted weights and comparisons use exact rationals.

| Four-prime support | `H≤3` | Replacement from `D=24` | Replacement from `D=28` |
|---|---:|---:|---:|
| `{2,5,7,r}` | 69 | 15 | 0 |
| `{2,3,q,r}`,`q≤47,r≤97` | 1721 | 774 | 1 |
| `{2,3,q,r}`,`q≤47,r≥101` | 120 | 36 | 0 |

The final cell has support `{2,3,5,7}` and truncated exponents `(4,3,1,1)`. Taking `L=15120` gives `B(L,28)=4225/3024>11/8=H−3`.

This handles every `n>56²`. For `2≤n≤3136` enumerate the complementary divisor orbits directly. Only 55 values of n satisfy `σ(n)≥3n+1`. After removing the endpoints, exactly 27 of these attain `2n`. All 27 can also attain `n−1` using internal orbits, and adding `1,n` gives a representation containing the endpoints. The authors' Theorem 5 thus covers the small cases. None of these arguments bounds k.

## Reproduction

Run `python -B strong_four_prime_moves.py` in this directory. The program uses the Python standard library. Its small-input sieve checks complementary divisor orbits directly. Question 21 remains open in general. [Case grouping and small-base verifier](./strong_four_prime_moves.py) · [Replacement certificates and two graph-bound checks](./strong_middle_moves.py)
