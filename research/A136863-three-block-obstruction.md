# A three-block obstruction from both ends of a square

Let $D=\{0,1,4,7\}$; call an integer or a real number digit-legal if its ordinary decimal expansion uses only $D$. No polynomial $P\in\mathbb Z_{\ge0}[z]$ with exactly three nonzero coefficients has every coefficient of $P$ and $P^2$ digit-legal. Thus any three fixed positive blocks at fixed distinct exponents, dilated by multiplying all exponents by the same sufficiently large integer, fail either in the input or its square. [OEIS A136863](https://oeis.org/A136863)

Remove a common monomial and write $P=U+Vz^i+Wz^j$, $0<i<j$. Its end squares force the last nonzero digits of $U,W$ to be 1. Legality of $2UV$ forces the last nonzero digit of $V$ to be 7. Unless $j=2i$, the isolated coefficient $V^2$ ends after stripping zeros in 9. Write $U=10^uA,V=10^vB,W=10^wC$. The two summands in $V^2+2UW$ have last nonzero digits 9 and 2. Their positions must coincide, so $2v=u+w$. We need
$$
 A,\ B,\ C,\ A^2,\ C^2,\ 2AB,\ 2BC,\ B^2+2AC
$$
all legal. If $A\ne C$, pad with leading zeros and take their first differing digit from the right, of difference $\delta$. At that position the square difference is $2\delta\bmod10$, as $A+C$ ends in 2. Since differences of digits in $D$ cannot be 2 or 8 modulo 10, only $\delta=\pm3,\pm7$ remain. But the digits of $2AB,2BC$ there differ by $4\delta\bmod10$ since $B$ ends in 7, giving 2 or 8 for every remaining choice. Thus $A=C$.

**Leading-digit lemma.** No positive reals $A,B$ make $A,B,A^2,2AB,B^2+2A^2$ all digit-legal. Normalize the first two digits as $A=(a+\alpha)10^r$, $B=(b+\beta)10^s$ with $0\le\alpha,\beta\le7/9$. Each of $a,b$ lies in $\{10,11,14,17,40,41,44,47,70,71,74,77\}$ (pad on the right when necessary). Let $F(L)$ be the smallest digit-legal integer at least $L$. From $A^2,2AB$ we need
$$
 81F(a^2)\le(9a+7)^2,\quad 81F(2ab)\le2(9a+7)(9b+7).
$$
The first test leaves $a=10,41$; the second gives respectively $b=47,70,71$ and $b=14,17$. To test the last expression divide it by $10^{2\max(r,s)}$ and take the floor, which must be legal. Put $a'=9a+7,b'=9b+7$. For $s<r,s=r,s>r$ respectively the three intervals are
$$
 [2a^2,\lfloor(200a'^2+b'^2)/8100\rfloor],\
 [2a^2+b^2,\lfloor(2a'^2+b'^2)/81\rfloor],\
 [b^2,\lfloor(100b'^2+2a'^2)/8100\rfloor].
$$

| $a,b$ | $s<r$ | $s=r$ | $s>r$ |
|---|---|---|---|
| 10,47 | 200–255 | 2409–2515 | 2209–2285 |
| 10,70 | 200–282 | 5100–5241 | 4900–5011 |
| 10,71 | 200–283 | 5241–5384 | 5041–5154 |
| 41,14 | 3362–3492 | 3558–3709 | 196–253 |
| 41,17 | 3362–3493 | 3651–3806 | 289–350 |

All fifteen intervals omit every legal integer; for instance the first legal integer above 4900 is 7000. This proves the lemma and, with $A=C$ above, the polynomial theorem. The [integer verifier](./a136863_three_block_check.py) reproduces the filters and the table. For $P(10^k)$ it suffices that every coefficient of both polynomials be less than $10^k$: they then occupy disjoint blocks. Overlapping blocks and carries between them remain possible for general integer inputs.
