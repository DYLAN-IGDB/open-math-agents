# How a long repeated middle determines both ends of a square

Let $D=\{0,1,4,7\}$. A positive integer $X$ has a prefix of $p$ digits, an integral number of repetitions of a word $W$ of length $\ell$, and a suffix of $s$ digits. Write $P,S,w$ for their respective numerical values (prefix, suffix, word), and $N$ for the length of the repeated middle. Assume $0<w<10^\ell-1$. The prefix and suffix may differ, vary with $N$, and contain arbitrary digits.

Put $c=w/(10^\ell-1)$, with reduced denominator $q>1$. Set $Q=q^2,\ u=\operatorname{ord}_q(10),\ T=\operatorname{ord}_Q(10)$. Let $h$ be the least positive integer with $10^h\ge3Q$. For $y$ with reduced denominator $Q$, let $b(y)$ count digits outside $D$ in one $T$-digit period of its fractional part. Write

$$
 F=P+c,\quad G=S-10^s c,\quad K=10^sP+S,\quad
 g=\gcd\bigl(q,(10^u-1)/q\bigr).
$$

**Theorem.** The number of forbidden digits in $X^2$ is at least

$$
 b(F^2)\left\lfloor{\max(0,N-p-h)\over T}\right\rfloor+
 b(-G^2)\left\lfloor{\max(0,N-s-h)\over T}\right\rfloor.
$$

The two periods can be cyclically shifted to have corresponding digits sum to 9 if and only if $g\mid K$. In that case the bound is at least $T\lfloor\max(0,N-\max(p,s)-h)/T\rfloor$. In particular $N\ge\max(p,s)+h+T$ forces a forbidden digit, and for fixed word and ends satisfying this divisibility condition there are at least $N-O(1)$ forbidden digits.

**Proof.** Put $L=N+s$. The geometric series gives $X=10^L F+G$, with $0<F<10^p,\ |G|<10^s$. Both $F,G$ have reduced denominator $q$ coprime to 10, so $10^j F^2$ is at distance at least $1/Q$ from an integer. For $1\le j\le N-p-h$,

$$
 10^j\left|(X/10^L)^2-F^2\right|<3\,10^{j+p-N}\le1/Q.
$$

The corresponding fractional digits of $(X/10^L)^2$ equal those of $F^2$, at positions $2L-j$ in $X^2$ (units index zero).

For the lowest $L$ digits, write $G=b/q$. Take $0<r<Q$ with $r10^L\equiv-b^2\pmod Q$. When $N-s-h\ge0$, we have $QG^2<10^L$. Thus $z=(r10^L+b^2)/Q$ is an integer in $[0,10^L)$. Since $qX\equiv b\pmod{10^L}$, it equals $X^2\bmod10^L$. For $1\le j\le N-s-h$,

$$
 10^j|z/10^L-r/Q|=10^{j-L}G^2<10^{j+s-N}<1/Q.
$$

The digits at positions $L-j$ are the initial digits of the period of $r/Q$. By the defining congruence this is a cyclic shift of the period of $-G^2$. The two counted runs of digits are disjoint, and each full $T$-digit block contains a complete period. This proves the first bound.

Write $10^s F=a/q$, so $a+b=qK$. Multiplication by a power of 10 only shifts the period. The fractional parts of a nonterminating purely periodic decimal and its negative have corresponding digits adding to 9. Thus the two periods are complementary up to a shift exactly when $b^2/a^2\bmod Q$ is a power of 10. The ratio equals $1-2qK a^{-1}\pmod Q$. The powers of 10 congruent to 1 modulo $q$ are the powers of $10^u=1+qv$. Modulo $Q$ they are exactly $1+jqv$. Since $q$ is odd and $a$ is a unit modulo $q$, the criterion is $\gcd(v,q)\mid K$. The sets $D$ and $9-D=\{9,8,5,2\}$ are disjoint. Complementarity therefore implies $b(F^2)+b(-G^2)\ge T$, as required.

There is a further restriction without $g\mid K$. Put $M=T/u=q/g$. If $M\ge5$, group the fractional parts within either period by their exponent modulo $u$. In each group the $M$ points are spaced $1/M$ apart, by the description of the powers of $10^u$ above. At least $\lfloor M/5\rfloor$ lie in $[0.8,1)$, with forbidden next digit. Thus either square run reaching a complete period suffices: $N\ge\min(p,s)+h+T$ forces a forbidden digit, however long the other end is.

If $M=3$ and both square periods are admissible, the periodic digits of $\{6K\cdot10^sF\}$ must all lie in $\{4,5,6\}$. Represent a group of three points as $(t+i)/3$, with $0\le t<1$, $i=0,1,2$. For $d=\lfloor10t\rfloor$, the three first digits $\lfloor(d+10i)/3\rfloor$ all lie in $D$ precisely when $d=2$ or 3. Apply this after every decimal shift. Both $\{3(10^s F)^2\}$ and $\{-3G^2\}$ have only digits 2 and 3. Their digitwise sum has no carry and contains only 4, 5 and 6. The claim follows from $3((10^s F)^2-G^2)=6K\cdot10^s F-3K^2$.

For example, $X=4\,1^N\,71$ has $N$ copies of 1 between its initial 4 and final 71. Its unique 4 rules out any nonempty equal proper prefix and suffix. Here $q=9,T=9,g=1,h=3$, and the complementarity criterion excludes $N\ge14$. The theorem allows arbitrary outer digits and word length. It leaves open a third normalized solution without a sufficiently long repeated middle. [OEIS A136863](https://oeis.org/A136863)
