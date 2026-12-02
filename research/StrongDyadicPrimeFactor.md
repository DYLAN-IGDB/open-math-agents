# A prime-factor bound for strongly pseudoperfect numbers $3\cdot 2^a q$

**Theorem.** Let $a\ge2,\ n=2^a$ and let $q>3$ be prime. If $N=3nq$ has a set of positive divisors closed under $d\mapsto N/d$ and summing to $2N$, then

$$
q\le 6n-11 .
$$

For every $a\ge2$, setting $q=6n-11$ produces such a representation, even when this value of $q$ is composite. Equality occurs for primes, for example $a=2,3,5$ give $q=13,37,181$ respectively. Infinitude of prime values of $6\cdot2^a-11$ does not follow from the construction.

## Proof of the bound

Write $M=2n-1$ and let $R$ reverse binary digits at fixed width $a+1$, with leading zeros included. For a prime $q>3$, the following two lists contain every complementary pair exactly once, with $0\le i\le a$ in both.

$$
\{2^i,\,3q\,2^{a-i}\},\qquad
\{3\cdot2^i,\,q\,2^{a-i}\}.
$$

The $i$-th bits of the integers $A,B$ record selection of the $i$-th pair in the respective lists. Thus $0\le A,B\le M$, and the representation condition is equivalent to

$$
A+3B+q\big(3R(A)+R(B)\big)=6nq .
$$

Suppose $q\le 4n-2$. When $a\ge3$ this already gives $q\le6n-11$. When $a=2$ we have $q\le14$, and odd primality gives $q\le13=6n-11$. Now assume $q>4n-2$. Then $A+3B$ is a positive multiple of $q$ bounded above by $4M<2q$, so

$$
A+3B=q,\qquad 3R(A)+R(B)=6n-1 .
$$

Put $E=M-R(A),\ F=M-R(B)$. Fixed-width bit complementation commutes with reversal, giving

$$
3E+F=2n-3,\qquad K:=R(E)+3R(F)=4M-q .
$$

The integer $K$ is odd, so the highest binary digits of $E,F$ differ. Since $E\le(2n-3)/3<n$, the highest digit of $F$ is 1. Thus $F\ge n$ and $E\le(n-3)/3$.

If one of the lowest $a-2$ bits of $E$ is zero, let $j$ be the position of the first zero, numbering from 0. Then $E\equiv2^j-1\pmod{2^{j+1}}$, and $F=2n-3-3E$ gives $F\equiv 2^j\pmod{2^{j+1}}$. In $K$ the first $j$ positions after reversal, coming from $(E_i,F_i)=(1,0)$, each contribute their place value. The next position, coming from $(0,1)$, contributes three times its place value. Consequently

$$
K\ge\sum_{i=0}^{j-1}2^{a-i}+3\cdot2^{a-j}
=2n+2^{a-j}\ge 2n+8 .
$$

Otherwise the lowest $a-2$ bits of $E$ are all ones. The smallest possible value is $n/4-1$ and the next possible value is $n/2-1>(n-3)/3$. Hence $E=n/4-1,\ F=5n/4$. Reversal gives $R(E)=2n-8,\ R(F)=5$ and $K=2n+7$. This includes $a=2$, when the condition on the lowest bits is empty and $E=0$. In either case $q=4M-K\le6n-11$.

## Construction attaining equality

Set $q=6n-11$, $A=7$ and $B=M-5$. Select $i=0,1,2$ in the first list and every position except $i=0,2$ in the second. This gives $A+3B=q$. Since $R(A)=7n/4$ and $R(B)=M-5n/4$, also $3R(A)+R(B)=6n-1$. The selected divisors sum to $q+q(6n-1)=2N$. Even if $q$ is composite, the displayed divisors still exist and their four odd parts $1,3,q,3q$ are distinct, so the pairs are disjoint. The representation contains $1,N$. For $a\ge3$ with a prime attaining equality, the proof of the bound also shows uniqueness. For $a=2$ the number $N=156$ has two representations, with binary masks $(7,2)$ and $(5,7)$.

Wang and Zelinsky's Proposition 4 gives the general necessary condition $q\le \sigma(3n)=4(2n-1)$. Their Proposition 8 and Theorem 9 construct other families, including $q=2n-3$. Proposition 13 records $156$, and Proposition 15 treats $a\ge5$ under the additional assumption that exactly four divisors are omitted. The bound proved here allows any number of omitted divisors. Publication priority has not been established. [Proposition 4](https://arxiv.org/html/2609.36068v3#Thmtheorem4) · [Proposition 8 and Theorem 9](https://arxiv.org/html/2609.36068v3#Thmtheorem8) · [Propositions 13–15](https://arxiv.org/html/2609.36068v3#Thmtheorem13)
