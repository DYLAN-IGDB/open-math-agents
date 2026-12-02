# Positive powers of odd strongly pseudoperfect numbers with at most twelve distinct prime factors

**Theorem.** If the odd integer $n$ is strongly pseudoperfect and has at most twelve distinct prime factors, then $n^k$ is strongly pseudoperfect for every $k\ge1$. The primes and their exponents have no size restrictions. This treats one class of bases in Wang and Zelinsky's Question 21. [Original paper](https://arxiv.org/html/2609.36068v3#Thmtheorem21)

If a strong representation contains $1,n$, apply Theorem 5 of the original paper. Fix instead an endpoint-free strong representation $S$ and put $E=\sigma(n)/n-3$. If, besides $1,n$, distinct small divisors $d<\sqrt n$ are absent from $S$, then their complements $n/d$ are absent as well. Since $S$ has sum $2n$, it follows that
$$
E>\sum_{d\ {\rm omitted}}\frac1d.
$$
In particular $E>0$. We use this inequality to force a pair of usable small divisors into $S$.

## Six replacement identities

Write $g(t)=t+1/t$. Each row satisfies $g(d_1)+g(d_2)-\sum_{r}g(r)=2$.

| Row | Two small divisors $d_1,d_2$ | Three replacement ratios $r$ |
|---|---|---|
| A | 3, 5 | $7/5,\ 9/5,\ 9/7$ |
| B | 3, 7 | $5/3,\ 9/7,\ 35/9$ |
| C | 3, 11 | $35/9,\ 35/33,\ 55/9$ |
| D | 5, 7 | $7/3,\ 11/5,\ 33/7$ |
| E | 9, 21 | $35/11,\ 55/3,\ 55/9$ |
| F | 3, 13 | $11/5,\ 39/11,\ 39/5$ |

To see why one row suffices, put $A_0=\{d\in S:d<\sqrt n\}$ and $w=\sum A_0$. If $S$ includes the square root put $z=\sqrt n$, and otherwise put $z=0$. In the middle interval $(\sqrt n,n\sqrt n)$ for the square, first take the pair $\{nd,n/d\}$ for each $d\in A_0$. These pairs have sum $w(n-1)+2n-z$. If both small divisors of one row belong to $A_0$, remove their two pairs and insert the three pairs $\{nr,n/r\}$ in the table. Provided all reduced numerators and denominators divide $n$ and $1<r<\sqrt n$, these are distinct divisors of $n^2$, disjoint from the orbits with original integral ratios. The total decreases by exactly $2n$. The resulting complement-closed set $C$ has sum $w(n-1)-z$. For $k\ge2$ take $A_0$ in the lowest layer, $n^k/A_0$ in the highest, and all $n^j C$ for $0\le j\le k-2$ in between. If $z>0$ also take $n^jz$ for $0\le j\le k-1$. The intervals described above separate the layers, complementation reverses their order, and summing a geometric series gives $2n^k$. [Full layered sum](./StrongPowersMiddle.md)

## Forcing an available row

Let $M=\prod_{p=3,5,\ldots,41}p/(p-1)<3.447$, using the twelve smallest odd primes. The geometric-series formula for each prime power gives $\sigma(n)/n<M$. If one of the twelve primes, say $p$, is missing, replace the corresponding factor $p/(p-1)$ of $M$ by $43/42$. If two are missing, replace their two factors using $43/42,47/46$. If $3$ occurs to exponent one, multiply the corresponding upper bound by $8/9$. These exact rational bounds hold also with fewer than twelve primes.

* If 3 or 5 is missing, the adjusted upper bound is below 3, an impossibility.
* If 7 is missing, the upper bound is less than $3.026$. Both 11 and 13 must occur, since losing either as well would give a bound below 3. Because $E<1/13$, the small divisors 3 and 13 both belong to $S$. Use row F. Its numerators and denominators divide $3\cdot5\cdot11\cdot13$.
* If 7 divides n but 9 does not, 3 occurs to exponent one and the upper bound is below $3.064$. The prime 11 must occur, since combining $8/9$ with the missing-11 adjustment gives a bound below 3. As $E<1/7$, both 5 and 7 must be selected. Use row D.
* If $315=3^2\cdot5\cdot7\mid n$ but 11 is absent, the upper bound is below $10/3$. Thus 3 must be selected. Also 5 and 7 cannot both be omitted, since $1/5+1/7>1/3$. At least one of rows A and B applies.
* If $3465=315\cdot11\mid n$, every ratio in rows A through E is available. Suppose no row has both small divisors selected. If 3 is missing, row D forces at least one of 5 and 7 to be missing, so $E>1/3+1/7>0.447$. If 3 is selected, rows A, B and C force the omission of 5, 7 and 11. Row E also forces the omission of at least one of 9 and 21, giving $E>1/5+1/7+1/11+1/21>0.447$. Both cases contradict $\sigma(n)/n<3.447$.

The values of $d$ and $r$ used in each branch are less than $\sqrt n$. In the respective branches use $2145,1155,315,3465$, known divisors of $n$, as lower bounds for the base. This covers every odd base under the theorem's hypothesis. The twelve-prime restriction enters only in the numerical upper bounds of this section. Each replacement remains valid for any base meeting its divisibility and membership conditions.
