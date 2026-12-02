# Strongly pseudoperfect representations of all powers from divisors of the base

Write `P(n)={d:d|n,1<d<n}`. For U⊂P(n) put `U*= {n/d:d∈U}` and `s(U)=Σ U`. An endpoint-free strong representation of n satisfies `S=S*, s(S)=2n`. The internal part of an extremely strong representation satisfies `T=T*, s(T)=n−1`, and adjoining 1 and n recovers the full representation. Wang and Zelinsky's Question 21 asks whether every positive power of every strongly pseudoperfect number is strongly pseudoperfect. Their Theorems 5 and 12 treat representations containing the endpoints. [Wang and Zelinsky](https://arxiv.org/html/2609.36068v3#S4)

## One certificate for every positive power

**Proposition.** Suppose n is strongly pseudoperfect. Assume its internal divisors contain sets U and V, and that integers c≥1 and e∈{0,1} satisfy

```
s(U)=cn,       s(U*)=2n−c−e,       V=V*,       s(V)=c(n−1)−e,
```

Then for every k≥2 the number nᵏ has a strong representation omitting 1 and nᵏ.

Select the following divisors.

```
U, n^(k−1) U*, and every n^j V for 1≤j≤k−2,
together with n^j for 1≤j≤k−1 when e=1.
```

The open intervals `(n^j,n^(j+1))` separate the layers, and the boundary points lie outside them. The end layers are complementary, and complementation preserves the union of the middle layers and the set of boundary points. For k=2 the middle V layers are empty. The total is

```
cn + (2n−c−e)n^(k−1)
   + (c(n−1)−e)Σ_(j=1)^(k−2) n^j
   + eΣ_(j=1)^(k−1) n^j = 2n^k.
```

The criterion tests only divisors of the base, with no subset-sum search for n² or larger numbers. Whether an arbitrary endpoint-free representation always produces U and V remains open.

### A local replacement in a given representation

Let S=S* be an endpoint-free strong representation. Take R⊂S and Q⊂P(n)∖S with R, R*, Q and Q* pairwise disjoint. Suppose

```
Σ_(r∈R) 1/r = Σ_(q∈Q) 1/q,        δ=s(R)−s(Q)∈{2,3},
```

First replace R* by Q* in S to obtain U, then replace R by Q to obtain V. The sum of U remains 2n, while both U* and V sum to 2n−δ. The proposition applies with c=2 and e=δ−2. The two replacements below work whenever the listed numbers divide n and satisfy the stated membership and disjointness conditions.

| R | Q | Common reciprocal sum | δ |
|---|---|---:|---:|
| {9,18} | {10,15} | 1/6 | 2 |
| {10,20} | {12,15} | 3/20 | 3 |

### Short certificates for three bases without an extremely strong representation

Suppose `n=mp`, where p is a prime not dividing m. Write `D_m={d:d|m,d>1}` and `r(A)=Σ_(d∈A) m/d`. For each row of the table obtain A and B by deleting the listed elements from `D_m`. Direct addition gives the last two columns.

| m | p | c | e | Deleted to obtain A | Deleted to obtain B | (s(A),r(A)) | (s(B),r(B)) |
|---:|---:|---:|---:|---|---|---|---|
| 240 | 683 | 1 | 1 | 12,48 | 3,4,6,8,10,15,16 | (683,479) | (681,239) |
| 360 | 1087 | 2 | 0 | 10,12,24,36 | 9,15,20,40 | (1087,719) | (1085,719) |
| 420 | 1231 | 2 | 1 | 7,21,84 | 12,15,28,60 | (1231,839) | (1228,839) |

All three rows satisfy

```
s(A)=p,            r(A)=2m−1,
s(B)=p−c−e,        r(B)=cm−1.
```

The base has the endpoint-free representation `S=A∪{pm/d:d∈A}`. Take
`U=A∪{pm/d:d∈B}` and `V=B∪{pm/d:d∈B}`. The layers divisible by p and coprime to p are disjoint, and neither includes an endpoint. Substitution of the four identities gives the three numerical conditions in the proposition. This constructs endpoint-free representations of every positive power of 163920, 391320 and 517020. Earlier certificates for n², n³ and n⁵ give representations containing the endpoints for every k≥2. Here a single certificate involving divisors of the base, independent of the exponent, also gives endpoint-free representations of the powers.

## An asymmetric condition for extremely strong representations

Suppose an internal set U satisfies `s(U)=s(U*)=n−1`, without requiring U to be complement-closed. Then `U∪nU*` is an internal certificate for an extremely strong representation of n². For any extremely strongly pseudoperfect b with internal witness `T_b`, the set `U∪nT_b∪nbU*` is such an internal certificate for n²b. Consequently, if n³ is also extremely strongly pseudoperfect, every nᵏ for k≥2 has this property. The condition can hold even if n is not extremely strongly pseudoperfect. For n=168 take `U={2,3,12,24,42,84}`. Both sums are 167. Its internal complementary pairs have weights 86, 59, 46, 34, 31, 29 and 26, whose subset sums include neither 167 nor 336.

Conversely, when `n=mp, p∤m, σ(m)<2p−1` and p is prime, this condition already forces n to be extremely strongly pseudoperfect. Write `U=A∪pB`, with A and B consisting of divisors of m and `1∉A, m∉B`. The two sums imply `s(A)≡r(B)≡−1 mod p`. Both quantities are below `2p−1`, so both equal p−1, and `r(A)=m−1`. Thus `A∪{pm/d:d∈A}` is complement-closed of sum n−1. This explains the endpoint-free lift for the three bases in the table.

## A finite test for all exponents in layers using every divisor of the base

Fix n. Layer j may contain any `n^j U_j` with `U_j⊂P(n)`, and internal boundary points may also be selected. Let `ε_j∈{0,1}` record the selection of the point nʲ, with `ε₀=ε_k=0`. Global complementation means `U_(k−1−j)=U_j*` and `ε_j=ε_(k−j)`. For an endpoint-free strong target use digit g=0 and terminal carry z=2. For the internal part of an extremely strong target use g=n−1 and z=0. The usual digit carries `h_j` satisfy

```
h₀=0,   h_k=z,   s(U_j)+h_j+ε_j = g+n h_(j+1).
```

Put `M=s(P(n))`. Every carry is bounded by `b=max(2,floor((M+1)/(n−1)))`, since an incoming carry at most b gives `M+1+b<(b+1)n`. Read layers simultaneously from both ends in state `(l,r,e)=(h_j,h_(k−j),ε_j)`, starting from `(0,z,0)`. There is an edge from `(l,r,e)` to `(a,b',f)` precisely when some `U⊂P(n)` satisfies

```
s(U)=g+na−l−e,         s(U*)=g+nr−b'−f.
```

After j steps, length 2j can close precisely when a reachable state has `l=r`. Length 2j+1 can close precisely when a reachable state admits an internal complement-closed set V with `s(V)=g+nr−l−e`. These conditions characterize the chosen layered model. Each representation supplies a path by reading its layers. Conversely, select U for each edge, reflect it as U* on the other side and close the center as above to recover a representation. There are only `2(b+1)²` states, and once a reachable set repeats, the sequence cycles forever. Thus a single finite calculation determines every exponent admitting a layered representation for fixed n. An exponent that fails the test might still use divisors outside these layers.

## Why layers of one fixed representation cannot suffice

Suppose the only permissible divisors come from the scalings `n^j S, 0≤j<k` of one specified endpoint-free representation S and the internal boundary points `n,…,n^(k−1)`. Even if each layer independently supplies an arbitrary subset of S subject only to global complementation, no endpoint-free strong representation exists in this model for k≥2.

Indeed, the raw digit sum in each layer is at most 2n, plus one possible boundary digit. The carries in base n are at most 2, since any endpoint-free strong base has n≥4. If the bottom subset is W, the top must use `W*`. The bottom has no boundary point 1, so `s(W)∈{0,n,2n}`. If W is empty, the top is empty and cannot produce terminal carry 2. If `s(W)=2n`, then W=S and the top layer alone contributes 2nᵏ despite a positive contribution from the bottom. If `s(W)=n`, the top must satisfy `2n−s(W*)≤3`, since a boundary digit adds at most 1 and the incoming carry at most 2. Thus `S∖W*` is empty or consists of the single member 2 or 3. Complementing back shows that the bottom removes from 2n at most one of `n/2` and `n/3`. Its sum cannot be n.

One example also rules out an extremely strong lift using those layers. Take `m=30240=2⁵·3³·5·7` and `σ(m)=4m`, and put `n=4m, S={2d:d|m}`. All members of the endpoint-free strong representation S are even. Every layer and every internal boundary point is even, so they cannot give the odd internal target nᵏ−1. Question 21 permits all divisors of nᵏ. This example rules out only the generality of using layers of one fixed representation.

For the three bases in the preceding table, even allowing all of P(n) in each layer gives no extremely strong certificate for any k≥2. All three satisfy `σ(n)≤4n−5` and `σ(m)<2p−4`. Thus the raw layer sum is at most `3n−6`, and adding a boundary digit and an incoming carry of at most 2 still gives less than 3n. Every digit of the extremely strong target nᵏ−1 is n−1. At the bottom, U satisfies `s(U)=qn−1`. Its complement at the top satisfies `s(U*)=n−t` with `1≤t≤4`. Decomposing `U=A∪pB` gives `s(A)≡−1 mod p, r(B)≡−t mod p`, which, by `σ(m)<2p−4`, gives `s(A)=p−1, r(B)=p−t` respectively. The top equation then gives `r(A)=m−1`, forcing n to be extremely strongly pseudoperfect, a contradiction. Thus the endpoint-free all-powers formula can use only scaled internal divisors of the base, whereas an extremely strong representation for these examples requires additional divisors.

### A general restriction for odd bases

Suppose n is odd and strongly pseudoperfect, with `σ(n)≤4n−5`. If for odd k≥3 the power nᵏ has an endpoint-free representation in the layered model using all original divisors, then n itself is extremely strongly pseudoperfect. This holds for every odd base meeting the hypotheses.

By Proposition 3 of the paper an odd strongly pseudoperfect n satisfies `n≡1 mod 4`. Every divisor d therefore satisfies `d≡n/d mod 4`, since the square of an odd integer is 1 modulo 4. In the two-sided carry equations `s(U)≡s(U*) mod 4`, so the state invariant is `l+r+e≡2 mod 4`, with its right side determined by the initial endpoint-free state `(0,2,0)`. All carries here are at most 2.

After the initial state the low carry must be positive. A zero carry would force the bottom U and the top U* to be empty, making terminal carry 2 impossible. Condition `na−l−e≥0` then shows inductively that the low carry remains positive. At an odd center a high carry r=0 would require a closed set of sum `nr−l−e<0`, which is impossible. The central state must satisfy `1≤l,r≤2` and `e∈{0,1}`, with their three entries summing to 2 modulo 4. The only possibility is `(1,1,0)`. Its central complement-closed set V has `s(V)=n−1`, giving an extremely strong representation of n.
