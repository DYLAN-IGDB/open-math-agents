# Separated blocks and repeated words in A136863

Let $D=\{0,1,4,7\}$. We examine two possible constructions of counterexamples: inserting increasingly large gaps between fixed blocks, and repeating a nonzero word after a fixed prefix. Neither analysis settles all finite integers. [OEIS A136863](https://oeis.org/A136863)

## Three separated blocks

Let $P(z)=A+Bz^i+Cz^j$, where $0<i<j$ and all three coefficients are positive integers with digits in $D$. For sufficiently large $k$, different powers in $P(10^k)^2$ occupy disjoint decimal blocks. The square is admissible exactly when every convolution coefficient is admissible.

Write $A=10^u\alpha,\ B=10^b\beta,\ C=10^v\gamma$, removing all trailing zeros. The endpoint squares $A^2,C^2$ force the units digits of $\alpha,\gamma$ to be 1. Admissibility of $2AB$ forces $\beta$ to end in 7. Unless $j=2i$, the isolated coefficient $B^2$ at $2i$ has last nonzero digit 9. The exponents must therefore form an arithmetic progression. More generally a polynomial with at least two terms must contain, measured from either endpoint, the position at twice the first gap from that endpoint.

When $j=2i$, the central coefficient is $B^2+2AC$. Its last nonzero digit is 9 if $2b<u+v$, and 2 if $2b>u+v$. Hence $2b=u+v$ and each of $2\alpha\beta,2\gamma\beta,\beta^2+2\alpha\gamma$ must use only $D$.

If both endpoints are known normalized solutions, enumerate the units, tens and hundreds of $\beta$. At each step extend with a digit in $D$ and check that digit in the three required expressions. Higher digits cannot change previously tested columns.

| $\alpha,\gamma$ | After units | After tens | After hundreds |
|---|---:|---:|---:|
| 1, 1 | 1 | 0 | 0 |
| 1, 1071 (either order) | 1 | 0 | 0 |
| 1071, 1071 | 1 | 1 | 0 |

This construction cannot produce a smallest unknown solution: an unknown endpoint would itself be smaller. With just two blocks, both normalized endpoints must end in 1, making the last nonzero digit of their doubled product 2.

## Denominators of repeated nonzero words

Suppose $\alpha$ has an eventually periodic decimal expansion of period $k$ and both $\alpha,\alpha^2$ use only $D$. Remove all factors of 2 and 5 from its reduced denominator to obtain $q$. Multiplying by a power of 10 leaves the digits admissible and gives $A/q$ with $\gcd(A,q)=1$. In the nonterminating case $q>1$ and $q\mid L=10^k-1$.

Shifting the square by $k$ places multiplies its numerator residue by $1+L$. Since $q^2\mid L^2$, the $t$-th iterate is $A^2(1+tL)\bmod q^2$. Its fractional parts are equally spaced, with orbit size
$$
 m=q^2/\gcd(q^2,L)=q/\gcd(q,L/q).
$$
An even $m$ would give two points differing by $1/2$, whose first digits differ by 5 modulo 10, impossible in $D$. If $m\ge5$, the spacing is at most $1/5$, so the orbit meets $[0.8,1)$. Hence $m\in\{1,3\}$ and $q^2\mid3(10^k-1)$.

Factoring $3(10^k-1)$ for $k=1,\ldots,36$ leaves the combined possibilities $q=3,9,11,27,33$. At their own minimal periods, 9, 11, 27 and 33 give $m=9,11,27,11$, respectively. Reduced fractions of denominator 3 repeat 3 or 6. Thus no nonterminating rational of period at most 36 has both expansions admissible. The program verifies all factorizations by multiplication and primality certificates.

Fix an admissible prefix $P$ and an admissible word $W$ of length $k$ containing a nonzero digit. Consider integers starting with $PW^r$, with an arbitrary suffix even as $r$ varies. Put the point after $P$. As $r\to\infty$, these values tend to $P+W/(10^k-1)$. If infinitely many $r$ gave admissible integers and squares, the limit square would be admissible too: digit strings with bounded integer-part length form a compact set and decimal evaluation is continuous. The digit 9 is absent, so an alternative representation ending in nines causes no difficulty. The limit is nonterminating because $W$ is nonzero and contains no 9. Consequently $r$ is bounded for $k\le36$. An all-zero word has a terminating limit and escapes this argument.

## A separate restriction on prime divisors

At $k=\operatorname{ord}_q(10)$, $m=\operatorname{ord}_{q^2}(10)/\operatorname{ord}_q(10)$. For an odd prime $p\nmid10$, put $d=\operatorname{ord}_p(10)$ and $e=v_p(10^d-1)$. Then $\operatorname{ord}_{p^n}(10)=d\,p^{\max(0,n-e)}$. Raising $1+cp^e$, with $p\nmid c$, to the $p$-th power increases its valuation after subtracting 1 by exactly one. Exponents coprime to $p$ preserve that valuation.

If the largest prime divisor $p\ge7$ of $q$ satisfies $10^{p-1}\not\equiv1\bmod p^2$, then $e=1$. No smaller prime power has unit-group order divisible by $p$. Thus $m$ is divisible by $p$, a contradiction. A sieve up to one million finds only 3 and 487 satisfying the congruence among primes coprime to 10. Also $\operatorname{ord}_{487}(10)=486=2\cdot3^5$ and $v_{487}(10^{486}-1)=2$.

If every prime factor of $q$ is at most one million, only 3 and 487 can occur. Otherwise take the largest other prime: neither smaller prime powers nor powers of 487 supply that prime in the order, giving the same contradiction. The exponent of 487 is at most one. For a pure power of 3 other than 3 itself, $m\ge9$. For $q=487\cdot3^s$, comparing the powers of 3 in the orders for $q,q^2$ gives $s\le4$. Long division for every reduced numerator of denominators $487,1461,4383,13149,39447$ encounters a forbidden digit in each orbit. This excludes every nonterminating denominator with all prime factors at most one million, without bounding its size or period.

## Template search

The program also tests normalized strings $PW^rS$, allowing $P,S$ to be empty or at most eight digits, $1\le |W|\le8$, at least one nonzero digit in $W$, and all $r\ge2$. At prefix $N$ let $C$ be the least admissible integer at least $N^2$. If $81C>(9N+7)^2$, every continuation fails, since any admissible fractional tail is at most $7/9$. For the remaining prefixes append each suffix whose low square digits pass, and test the full square. The search examined 11,270,988 prefix–word combinations and 31,028 complete squares; the longest candidate had 33 digits. No counterexample appeared. An integer can have several representations by templates.

Run **python3 -B a136863_block_families.py --periods --templates** in this directory. The verifier uses **a136863_leading.py**. Its periods option obtains candidate factorizations from GNU coreutils **factor**, verifies their products, and certifies larger prime factors $p$ by exhibiting a residue of order $p-1$.
