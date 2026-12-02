# A middle layer of divisors of the square gives representations of all powers

Let `S` be a strongly pseudoperfect representation of `n>1`, so it is closed under `d↦n/d` and satisfies `ΣS=2n`. The following sufficient criterion for Wang and Zelinsky's Question 21 requires one subset-sum calculation for the square. It then gives explicit representations of every positive power. [Question 21](https://arxiv.org/html/2609.36068v3#Thmtheorem21)

## Construction for an arbitrary base

Let `A={d∈S:d²<n}`, `A*={n/d:d∈A}` and `w=ΣA`. If `√n∈S` put `z=√n`, and otherwise put `z=0`. Thus `ΣA*=2n−w−z`. Suppose there exists a set `C⊂Div(n²)` such that

1. every `d∈C` satisfies `√n<d<n√n`,
2. `C` is closed under `d↦n²/d`,
3. `ΣC=w(n−1)−z`.

Then every `n^k` is strongly pseudoperfect. For `k≥1` take `A` at the lower end and `n^(k−1)A*` at the upper end, with `n^j C (0≤j≤k−2)` in between. If `z>0`, also take each `n^j z (0≤j≤k−1)`.

Every selected number divides `n^k`. The middle sets lie in the open intervals `(n^j√n,n^(j+1)√n)`. The first and last sets lie on opposite sides of all these intervals, and each extra multiple of the square root occupies a separate boundary point. Thus there is no repetition. Complementation `d↦n^k/d` exchanges the end sets, sends middle set `j` to middle set `k−2−j` and sends boundary point `n^j z` to `n^(k−1−j)z`. The total sum is

```
w + n^(k−1)(2n−w−z)
  + (w(n−1)−z) Σ_(j=0)^(k−2) n^j
  + z Σ_(j=0)^(k−1) n^j = 2n^k.
```

Equivalently, it suffices for `n²` to have a strong representation agreeing exactly with `S` in the region `d<√n` and making the same choice at the boundary point `√n`, when it exists. This square representation then yields representations of every power. Indeed, complementation for `n²` determines all points above `n√n` and the upper boundary. The remaining points form the set `C` above. The criterion leaves open whether every original representation admits such an extension.

## An exact square test when the prime p occurs to the first power

Suppose `n=mp`, with p prime and `p∤m`. Let `A` contain precisely the members of `S` not divisible by p. Then `A⊂Div(m)` and `S=A∪{mp/d:d∈A}`. Putting `r(A)=Σ_(d∈A) m/d` gives `ΣA+p r(A)=2mp`, so there is an integer `c>0` with `ΣA=cp, r(A)=2m−c`.

**Proposition.** Fix such an original representation `S`. The following conditions are equivalent. Either one gives strong representations of all `n^k`.

1. `n²` has a strong representation with A as its set of members coprime to p.
2. Among `Div(m²)` there is a complement-closed set `B` of sum `c(n−1)`.

In a square representation the members of p-adic valuation 2 are uniquely determined by A as `n²/A`. The remaining members have the form `pB`, with complementation corresponding to `b↦m²/b`. The already prescribed terms have sum `cp+n·p(2m−c)`, hence `ΣB=c(n−1)`. The converse, and every higher power, follow from the same formula.

```
A ∪ {n^k/d : d∈A} ∪ ⋃_(j=0)^(k−2) p n^j B.
```

The end layers have p-adic valuations 0 and k, and the middle layers have valuations `1,…,k−1`, so they are disjoint. Every term divides `n^k`. Closure of B gives closure of the full set, whose sum is

```
cp + p^k m^(k−1)(2m−c) + pc(n−1) Σ_(j=0)^(k−2) n^j = 2n^k.
```

In the middle p-adic layer of `n²` this permits arbitrary divisors of `m²`. Selecting only `Div(n)` in layers based on the original number would miss this freedom. When `p>m` and `A⊂Div(m)` the construction also meets the interval conditions of the first section.

### Three explicit bases

In each row `Div(m)∖({1}∪R)` specifies A. To obtain B start with all `Div(m²)` and delete the complementary orbits indexed by L. Thus for each `d∈L` remove both members of the pair `d,m²/d`. All three rows have `c=1`.

| m | p | R | L | `ΣDiv(m²)` | `ΣB` |
|---:|---:|---|---|---:|---:|
| 240 | 683 | 12,48 | 3,10,12,18,20,25,30,32 | 205933 | 163919 |
| 360 | 1087 | 10,12,24,36 | 3,8,15,18,24,30 | 476377 | 391319 |
| 420 | 1231 | 7,21,84 | 2,4,6,12,18,20 | 712101 | 517019 |

The following executable Python code checks the representations for the original bases, the inner layer of each square and the sums. It also constructs the actual sets for the first eight exponents.

```python
from math import isqrt

def divisors(m):
    return {z for d in range(1, isqrt(m)+1) if m % d == 0
            for z in (d, m//d)}

cases = (
    (240, 683, {12,48}, {3,10,12,18,20,25,30,32}),
    (360, 1087, {10,12,24,36}, {3,8,15,18,24,30}),
    (420, 1231, {7,21,84}, {2,4,6,12,18,20}),
)
for m, p, R, L in cases:
    n = m*p
    A = divisors(m) - {1} - R
    B = divisors(m*m) - L - {m*m//d for d in L}
    assert sum(A) == p and sum(m//d for d in A) == 2*m-1
    assert {m*m//b for b in B} == B and sum(B) == n-1
    for k in range(1, 9):
        N = n**k
        S = A | {N//d for d in A}
        for j in range(k-1):
            S.update(p*n**j*b for b in B)
        assert all(N % d == 0 for d in S)
        assert {N//d for d in S} == S and sum(S) == 2*N
```

Question 21 remains open in general. It is unknown here whether the square of an arbitrary base always has a representation preserving the prescribed region of some original representation.
