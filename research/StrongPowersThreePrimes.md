# Positive powers of strongly pseudoperfect numbers with at most three distinct prime factors

**Theorem.** If `n` is strongly pseudoperfect and has at most three distinct prime factors, then `n^k` is strongly pseudoperfect for every integer `k≥1`. The proof uses the ten rational identities below and needs no search over individual bases. [Wang and Zelinsky's Question 21](https://arxiv.org/html/2609.36068v3#Thmtheorem21)

### Lifting one local replacement to every power

If `n` has a strong representation containing `1,n`, the result follows from Wang and Zelinsky's Theorem 5. Otherwise take an endpoint-free strong representation `S`, so `S⊂Div(n)`, `n/S=S`, `ΣS=2n` and `1,n∉S`. Put `A={a∈S:a²<n}` and `w=ΣA`. If the square root belongs to S put `z=√n`, and otherwise put `z=0`. Every `a∈A` exceeds 1. Write `g(r)=r+1/r` for `r>1`, and set `g(1)=1` because the central divisor occurs once.

In `Div(n²)` take, for each `a∈A`, the complementary pair `{na,n/a}`. The set S consists of A, the complements n/A, and the square root if present. These disjoint new orbits therefore have sum `nw+(2n−w−z)=w(n−1)−z+2n`. Each row of the table below specifies a set `R` of distinct integers and a set `Q` of distinct ratios satisfying

```
Σ_(r∈R) g(r) − Σ_(q∈Q) g(q) = 2.
```

If `R⊂A`, the first-column condition `L|n` holds, and all ratios in the row are less than `√n`, remove the orbits indexed by R and add `{nq,n/q}` for `q∈Q`. The numerator and denominator of each reduced q divide L, so the new terms are integer divisors of `n²`. All nonintegral ratios in Q exceed 1 and differ from every original integral ratio. For `q=1` add n just once. The resulting set C lies in `(√n,n√n)`, is closed under complementation and satisfies `ΣC=w(n−1)−z`.

| L | R | Q |
|---:|---|---|
| 24 | 8 | 1,4/3,8/3 |
| 36 | 4,6 | 1,9/2,9/4 |
| 30 | 3,5 | 5/2,10/3 |
| 30 | 2,6 | 1,6/5,10/3 |
| 60 | 10 | 5/4,6/5,15/4 |
| 180 | 9 | 4/3,9/5,20/9 |
| 60 | 12 | 1,5/3,20/3 |
| 42 | 2,7 | 7/3,14/3 |
| 504 | 12 | 1,9/2,9/7,12/7 |
| 264 | 11 | 4/3,24/11,33/8 |

For any `k≥1` take `A` and `n^k/A`, and take `n^j C` for `0≤j≤k−2`. If `z>0` also include `n^j z` for `0≤j≤k−1`. The first and last layers lie on opposite sides of all the open middle intervals `(n^j√n,n^(j+1)√n)`. The boundary points are distinct and lie outside those intervals. Thus there is no repetition. The map `d↦n^k/d` exchanges the first and last layers, reverses the order of the middle layers, and reverses the order of the boundary points. A geometric sum gives the total

```
w+n^(k−1)(2n−w−z)+(w(n−1)−z)Σ_(j=0)^(k−2)n^j
  + zΣ_(j=0)^(k−1)n^j = 2n^k.
```

### The divisor sum forces an available replacement

Write `h(n)=σ(n)/n`. Since `1,n` are both omitted, `h(n)≥3+1/n>3`. When all other conditions for a row hold but R is not contained in the representation, at least one divisor `n/d` with `d∈R` is also omitted. For pairwise disjoint R from different rows these omitted complements are distinct from each other and from the endpoints. Thus simultaneous failure of those rows implies

```
h(n) ≥ 3+1/n+Σ_over_rows (1/max R).
```

With at most two distinct prime factors, `h(n)<(2/1)(3/2)=3`, so only three distinct primes remain to consider. If all three are odd, `h(n)<(3/2)(5/4)(7/6)<3`. If 2 divides the base but 3 does not, `h(n)<2(5/4)(7/6)<3`. Hence `n=2^a 3^b p^c` with `p≥5` prime and `a,b,c≥1`. Bounding the geometric series gives

```
h(n)<3p/(p−1),
h(n)<[3p/(p−1)](1−1/2^(a+1)),
h(n)<[3p/(p−1)](1−1/3^(b+1)).
```

Consequently `2^(a+1)>p` and `3^(b+1)>p`.

- **p≥13.** We have `a≥3,b≥2`, so 72 divides n. Use `R={8}` and `{4,6}`. If both fail, the additional omitted proportion is at least `1/8+1/6=7/24`, whereas `h(n)−3<3/(p−1)≤1/4`.
- **p=11.** Again `a≥3,b≥2`, hence `792|n`. In addition to the previous two rows take `R={11}`. If all three fail, the omitted proportion is at least `1/8+1/6+1/11=101/264>3/10`, a contradiction.
- **p=7.** We have `a≥2`. If `a=2` then `h(n)<(7/4)(3/2)(7/6)=49/16`. If `b=1` then `h(n)<2(4/3)(7/6)=28/9`. Both bounds are less than `3+1/7`, so `R={2,7}` is available, and `n≥84>7²` here. If `a≥3,b≥2` then `504|n`. Use `R={8},{4,6},{2,7},{12}`, with L=504 in the last row. If all four fail, the additional omitted proportion is at least `1/8+1/6+1/7+1/12=29/56>1/2`, whereas `h(n)<7/2`.
- **p=5.** We have `a≥2`. If `a=2` then `h(n)<(7/4)(3/2)(5/4)=105/32`. If `b=1` then `h(n)<2(4/3)(5/4)=10/3`. Use `R={3,5},{2,6}`. Their joint failure adds an omitted proportion of at least `1/5+1/6=11/30`, exceeding both upper bounds after subtracting 3. In this case `n≥60>6²`. If `a≥3,b≥2` then `360|n`. Add `R={8},{9},{10},{12}` to the two earlier rows, using L=60 in the last row. Failure of every row would omit an additional proportion of at least `1/5+1/6+1/8+1/9+1/10+1/12=283/360>3/4`, contradicting `h(n)<15/4`.

The least bases in the respective higher-exponent branches are `72·13,792,504,360`. Each exceeds the square of every integer or fractional ratio used in its branch. This exhausts the possibilities. For more prime factors the same replacements remain exponent-independent sufficient conditions. Question 21 remains open in general. [Known theorem for representations containing the endpoints](https://arxiv.org/html/2609.36068v3#Thmtheorem5)
