# A central zero gap and the cost of recognizing square digits

Let $D=\{0,1,4,7\}$. A positive integer $x$ is a solution if both $x$ and $x^2$ use only digits in $D$. Removing trailing zeros gives a normalized solution. The results below apply to unbounded lengths. [OEIS A136863](https://oeis.org/A136863)

## A central zero gap

**Theorem 1.** Write a normalized solution as positive decimal blocks $A,B$, of respective lengths $u,v$, separated by $g$ zeros. Then $g<\max(u,v)$. In particular, the middle $k$ places of a $3k$-digit normalized solution contain a nonzero digit.

A solution begins with 1 or 4: a leading 7 puts the normalized significand in $[7,7+7/9]$, whose squares begin with 49, 5 or 6. Set $q=g+v$. If $g\ge\max(u,v)$, then $B^2<10^{2v}\le10^q$. The leading digit of $A$ gives $2A<10^u$, so $2AB<10^{u+v}\le10^q$. Thus
$$
 x^2=A^2\,10^{2q}+2AB\,10^q+B^2
$$
has three disjoint blocks. Admissibility of the endpoint squares forces both $A,B$ to have last nonzero digit 1, whereas $2AB$ has last nonzero digit 2. See also [Separated blocks](./A136863-block-families.md). If the middle $k$ digits vanished, extending that gap maximally would give $g\ge k$, $u,v\le k$.

Each inequality yields a separate descent at a maximal gap, where $A$ ends and $B$ begins in a nonzero digit. If $g\ge v$, then $B^2<10^q$, so $B^2$ occurs as the low block and $B$ is a smaller solution. The square digit at $q$ is $2AB\bmod10$; since $B$ ends in 1, $A$ must end in 7. If $g\ge u$, put $\varepsilon=B/10^q<10^{-g}$. Since $2A+1\le10^u$,
$$
 0<(A+\varepsilon)^2-A^2=(2A+\varepsilon)\varepsilon<10^{u-g}\le1.
$$
Thus $A^2=\lfloor x^2/10^{2q}\rfloor$ is a prefix and $A$ is a smaller solution. For a least unknown normalized solution, $g\ge u$ forces $A\in\{1,1071\}$ and $g\ge v$ forces $B\in\{1,1071\}$.

Independently, $2AB$ always has a forbidden leading digit if $A,B$ are positive solutions. Normalize their significands. For a leading 1, second digits 1, 4, 7 place the square in $[1.21,1.39),[1.96,2.19),[2.89,3.17)$, respectively, all impossible. This leaves $[1,1.1)$. For a leading 4, second digits 0, 4, 7 produce $[16,16.64),[19.36,20.06),[22.09,22.84)$, leaving $[4.1,4.2)$. Trailing fractional zeros are allowed. Doubling a product of these two types gives intervals $[2,2.42),[8.2,9.24),[33.62,35.28)$, each with a forbidden leading digit.

## Memory for synchronous digit recognition

Read pairs of allowed digits from the units upwards, for a total of $N$ pairs representing $x,y$; leading zeros are permitted. Both units digits are promised to be 1. The task is to recognize exactly $y\equiv x^2\bmod10^N$.

**Theorem 2.** For $a\ge4,\ k=2a-1,\ N=2k+1$, any deterministic exact one-pass algorithm needs at least $F_{a-2}$ distinct states after the first $k$ pairs, with $F_0=0,F_1=1$. Thus it needs linearly many bits of working memory in $N$, even if it knows $N$ in advance.

If an allowed $j$-digit suffix $r\equiv1\bmod10$, $j\ge1$, has an allowed low square, one can append $d\in\{0,1,4\}$. Writing $C=\lfloor r^2/10^j\rfloor\bmod10$, the new output digit is $(C+2d)\bmod10$. For $C=0,\ldots,9$, respectively choose $d=0,0,1,4,0,1,4,0,1,1$. A Lean proof is in [A136863LowPrefix.lean](./A136863LowPrefix.lean).

Take $S$ containing $a$ and an arbitrary nonadjacent subset of $[a+2,2a-3]$. Put $r=1+7\sum_{i\in S}10^i$. The first quadratic tail contribution occurs only at $2a$, so
$$
 r^2\equiv1+14\sum_{i\in S}10^i\pmod{10^{k+1}}.
$$
The blocks 14 do not overlap. The first $k$ output digits are allowed and digit $k$ is zero. The interval has length $a-4$, giving $F_{a-2}$ nonadjacent subsets including the empty set. Each produces a distinct prefix, paired with $s=r^2\bmod10^k$.

For each prefix, choose input extension 0 or 7, with respective next output digits 0 and 4. Extend both paths to $N$ places by the lemma. Denote their suffixes by $(U_i,V_i)$, $i=1,2$, of length $t=N-k=k+1$. Their input units differ by $\pm7\bmod10$.

If another prefix $(r',s')$ reached the same state, both continuations would also be accepted there. For each continuation subtract the two square congruences to remove $V_i$, and then subtract the equations for the two continuations. This yields
$$
 10^{k+t}\mid2\cdot10^k(r-r')(U_1-U_2).
$$
Since $U_1-U_2$ is coprime to 10, $10^{k+1}\mid 2(r-r')$, impossible because $0<|2(r-r')|<2\cdot10^k$. The prefixes therefore require distinct states.

The theorem concerns simultaneous access to an input and its proposed square. Reading only $x$ to recognize complete integer solutions is a different task. Neither result classifies every solution.
