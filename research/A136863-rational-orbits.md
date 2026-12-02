# Periodic obstructions after an arbitrary decimal prefix

Let $D=\{0,1,4,7\}$. Use the usual decimal expansion, with trailing zeros for a terminating decimal. The results allow any integer part and an arbitrarily long nonperiodic prefix.

**Theorem 1.** Suppose $x>0$ is rational and both $x,x^2$ use only $D$. Remove all factors of 2 and 5 from the reduced denominator of $x$, leaving $q>1$. The ratio of the least period of the square to that of $x$ is either 1 or 3. For any period block of $x$ of length $p$, written as an integer $W$ with leading zeros allowed,
$$
 10^p-1\mid3W^2 .
$$
Both conclusions require only admissibility of the square. If the ratio is 3, then at any cut beyond the square's preperiod, the fractional part of three times the remaining square tail uses only digits 2 and 3.

**Theorem 2.** Scale $x$ into $[1,8)$; $x$ may now be a terminating decimal. Suppose its first $u$ fractional places are followed by repetitions of a word $W$ of length $p$ and $10^p-1\nmid3W^2$. Put
$$
 A=10^p-1,\quad g=\gcd(W,A),\quad q=A/g,\quad k=q/\gcd(q,g).
$$
If at least $2u+(k-1)p+3$ fractional places are specified through the last repeated block, then $x,x^2$ cannot both be admissible, whatever follows. Decimal scaling makes this a test for integer prefixes of arbitrary length, with neither initial prefix nor repeated word fixed in advance.

## Equally spaced points in a residue class

Clear the preperiod by writing $10^u x=b/q$ with $\gcd(b,q)=\gcd(10,q)=1$. Let $T=\operatorname{ord}_q(10)$ and $s=(10^T-1)/q$. After $2u+jT$ places the fractional part of the square is
$$
 \left\{\frac{b^2 10^{jT}}{q^2}\right\}
 =\left\{\frac{b^2}{q^2}+j\frac{b^2s}{q}\right\}.
$$
These are $K=q/\gcd(q,s)$ points equally spaced by $1/K$ on the circle. Thus $\operatorname{ord}_{q^2}(10)=KT$. Since $K$ divides $q$, which is coprime to 10, either $K\in\{1,3\}$ or $K\ge7$. In the latter case the orbit meets $[0.82,0.98]$, an interval of length greater than $1/7$, giving a next digit 8 or 9.

Apply the same calculation to any period $p$. For the given block $W$, $\{10^u x\}=W/A$, so $q=A/g$ and $(10^p-1)/q=g$. The orbit size $k=q/\gcd(q,g)$ must divide 3. This is equivalent successively to $q\mid3g,\ A\mid3g^2,\ A\mid3W^2$.

## The three-point case

Let $K_D\subset[0,1)$ be the set of fractions with all digits in $D$. At any position beyond the square's preperiod, the three possible sorted tails for $K=3$ are $s,s+1/3,s+2/3$ with $0\le s<1/3$. All three belong to $K_D$ if and only if $3s$ uses only 2 and 3. Indeed $s+2/3\le7/9$ gives $s\le1/9$, and $s+1/3\in[1/3,4/9]$ must have tenths digit 4, so $s\ge1/15$. Multiplying all three by 10 and taking fractional parts gives another admissible triple. For its smallest member $s'$, write $10s=j/3+s'$, where $j=\lfloor30s\rfloor\in\{2,3\}$. Iterating $3s=(j+3s')/10$ proves necessity. Conversely, if $3s$ uses only 2 and 3 then $2/27\le s\le1/9$. Deleting the first digit of $3s$ preserves the property, and the original three tenths digits belong respectively to $\{0,1\},\{4\},\{7\}$. Iteration proves sufficiency. Three times any member has fractional part $3s$, proving the additional assertion.

## Passing from a rational limit back to an integer prefix

Let $R$ share the initial prefix and repeat $W$ forever, and let $z$ share its first $L$ fractional digits. If both use only $D$, $|z-R|\le(7/9)10^{-L}$, hence $|z^2-R^2|<(112/9)10^{-L}$ in $[1,8)$. The orbit above gives $j=2u+vp,\ 0\le v<k$, with $\{10^jR^2\}\in[0.82,0.98]$. For $L\ge2u+(k-1)p+3$, we have $10^j|z^2-R^2|<0.013$. Thus $\{10^jz^2\}\in(0.8,1)$, giving a forbidden next digit. Moving the point to normalize an integer moves the square's point without changing its digits.

## Denominators with small prime factors

**Corollary.** If every prime divisor of the denominator of a positive rational $x$ is at most 487, and $x,x^2$ use only $D$, then $x$ terminates. Prime multiplicities are unrestricted.

Write $q=\prod_{\ell}\ell^{a_\ell}$. Theorem 1 gives $q^2\mid10^{3T}-1$. Since $10^T\equiv1\bmod\ell$ for each odd $\ell\mid q$, binomial expansion or lifting the exponent gives
$$
 2a_\ell\le v_\ell(10^T-1)+v_\ell(3).
$$
If the largest prime factor is $p\ge7$, the orders at the other prime powers divide $\ell^{a_\ell-1}(\ell-1)$, coprime to $p$. Put $c=v_p(10^{p-1}-1)$. Lifting at $p$ gives $\operatorname{ord}_{p^a}(10)=\operatorname{ord}_p(10)p^{\max(0,a-c)}$, so $v_p(10^T-1)=\max(c,a_p)$. Therefore $c\ge2a_p$, in particular $10^{p-1}\equiv1\bmod p^2$.

Among odd primes at most 487 other than 5, only 3 and 487 satisfy this congruence. Modular exponentiation gives $\operatorname{ord}_{487}(10)=486=2\cdot3^5$ and $v_{487}(10^{486}-1)=2$, so 487 occurs at most once in $q$. If another prime below 487 other than 3 occurs, take the largest such $p$. It divides neither 486 nor the totient of a smaller prime power; the same argument would again force $10^{p-1}\equiv1\bmod p^2$, a contradiction.

For $q=3^a$, $v_3(10^T-1)=\max(2,a)$, so $2a\le\max(2,a)+1$ gives $a=1$. For $q=487\cdot3^a$, $v_3(10^T-1)=\max(7,a)$, so $a\le4$. This leaves $q=3,487,1461,4383,13149,39447$. Partition the reduced residues into orbits of $r\mapsto10r\bmod q$ and inspect $\lfloor10r/q\rfloor$ at each step. There are respectively 2, 1, 2, 6, 18 and 54 orbits, with no wholly admissible orbit. The accompanying [integer verifier](./a136863_rational_orbits.py) checks the primes and orbits.

The restriction rules out certain continuations of arbitrary integer prefixes and an infinite family of nonterminating rational limits. It does not classify terminating decimals or settle the integer conjecture.
