# A counterexample to McCormack and Zelinsky's Question 39

**163920 is strongly pseudoperfect, and every strongly pseudoperfect representation of it omits both 1 and 163920.** This gives a negative answer to McCormack and Zelinsky's Question 39. A strongly pseudoperfect representation is a set of positive divisors closed under $d\mapsto n/d$ whose sum is $2n$. Question 39 asks whether every number with such a representation also has one containing $n$. A representation contains $n$ precisely when it contains 1. [Original question and definitions](https://arxiv.org/html/2312.11661v4#Thmtheorem39)

## A strongly pseudoperfect representation

Take $m=240,\ p=683,\ n=mp=163920$. It is pseudoperfect in the usual sense as well, since $n=n/2+n/3+n/6$ is a sum of three distinct proper divisors. As $p$ is prime and $p\nmid m$, all complementary pairs are indexed exactly once by $a\mid m$. Pair $a$ is $\{a,p(m/a)\}$. In particular, index $a=1$ corresponds to the endpoints $\{1,n\}$.

Put $\sigma(m)=(1+2+4+8+16)(1+3)(1+5)=744$. Delete the three pairs with indices $T=\{1,12,48\}$ and keep all the others. The deleted indices sum to 61, and their corresponding values of $m/a$ sum to $240+20+5=265$. Thus the retained divisors sum to

$$
(744-61)+683(744-265)=683(1+479)=2n.
$$

## Excluding every representation that contains the endpoints

Let $R$ be the indices retained in any strongly pseudoperfect representation, and write $A=\sum_{a\in R} a$ and $B=\sum_{a\in R}m/a$. The equation $A+pB=2mp$ gives $p\mid A$. Since $0<A\le744<2p$, we obtain $A=683$ and $B=479$. Its deleted set $T$ must therefore satisfy

$$
\sum_{a\in T}a=61,\qquad\sum_{a\in T}240/a=265.
$$

If the endpoints are retained, then $1\notin T$. The possible members of $T$ are therefore

$$
D=\{2,3,4,5,6,8,10,12,15,16,20,24,30,40,48,60\}.
$$

The value of $240/a$ is odd only for $a=16$ or $48$. Since $16+48>61$, exactly one of these two indices occurs. The complementary sum must also equal $265\bmod15=10$ modulo 15. The table lists all subsets with ordinary sum 61 that pass both tests.

| $T$ | $\sum_{a\in T}240/a$ |
|---|---:|
| $\{2,6,10,12,15,16\}$ | 235 |
| $\{3,4,6,8,16,24\}$ | 235 |
| $\{2,4,5,6,8,16,20\}$ | 325 |
| $\{2,3,8,48\}$ | 235 |

None of the four values equals 265, a contradiction. The following integer enumeration checks that the table is exhaustive.

~~~python
from itertools import combinations

D = [d for d in range(2, 62) if 240 % d == 0]
for k in range(len(D) + 1):
    for T in combinations(D, k):
        if sum(T) != 61:
            continue
        b = sum(240 // d for d in T)
        if b % 2 and b % 15 == 10:
            print(T, b)
~~~

A separate subset-sum computation tests other bases. For $n>1$ an endpoint-free strong representation requires $\sigma(n)\ge3n+1$. In the range $n\le10^6$, exactly 20,173 numbers meet this necessary condition. Remove the endpoint pair and run a 0–1 subset-sum calculation on the weights of the remaining complementary pairs, counting a fixed square root once. Reachability of $n-1$ is equivalent to a representation containing the endpoints. Reachability of $2n$ is equivalent to an endpoint-free representation. Exactly 163920, 391320 and 517020 attain only the latter target in this range. Hence 163920 is the least counterexample to Question 39. Run `python strong_pseudoperfect_check.py --through 1000000` in this directory to reproduce the computation. [Certificate and general verifier](./strong_pseudoperfect_check.py)

## Relation to closure under powers

Wang and Zelinsky's Question 21 asks whether every positive power of a strongly pseudoperfect number is strongly pseudoperfect. Their Theorem 5 proves this when the base has a representation containing the endpoints. The counterexample to Question 39 rules out applying that theorem directly to every base. For $N=163920^2$, take the complementary orbits specified by their smaller members $1,2,5,8,9,16,900,3840,68300$. Their union sums to $2N$ and includes both endpoints. Consequently every positive even power of $163920$ is strongly pseudoperfect. [Power-closure question and theorem](https://arxiv.org/html/2609.36068v3#S4)

The sources checked on December 2, 2026 include the original paper, the October 2026 third version of Wang and Zelinsky, the OEIS entry and Peter Taylor's 2025 project. The OEIS orbit test allows either choice of endpoints. Taylor computes odd strongly pseudoperfect numbers. The sources checked do not record the distinction above for these even numbers. The search did not include unpublished manuscripts, and priority remains unestablished. [OEIS A334405](https://oeis.org/A334405/internal) · [Taylor's computations and code](https://cheddarmonk.org/maths/strongly_pseudoperfect_numbers/)
