# Extending the fixed first two coefficients $1071+47017z$

Call a nonnegative integer admissible if all its decimal digits lie in $D=\{0,1,4,7\}$. Put $A=1071,\ B=47017,\ M=2A=2142$. Then $A^2=1147041,\ 2AB=100710414$.

If every coefficient of a finite polynomial $P(z)=A+Bz+\cdots$ and its square is admissible, $P$ must have at least six nonzero terms. The other exponents, coefficient lengths and trailing zeros are unrestricted. On the other hand, there is an infinite formal power series $P$ all of whose coefficients and square coefficients are admissible. Thus checking any fixed number of coefficients from the low end cannot exclude this start. No finite polynomial yielding a counterexample is obtained here.

## Ruling out at most five terms

Write $p_i=[z^i]P$, taking missing terms to be zero. Since $B^2$ ends in 9, the coefficient $B^2+2Ap_2$ forces $p_2\ne0$. The enumeration below excludes degree at most 2. Hence if more terms occur, the fourth nonzero exponent $i$ is at most 4: otherwise the first five square coefficients equal those of the three-term polynomial squared.

If a fifth term with exponent $j$ is the highest term, $p_j^2$ admissible implies that $p_j$ stripped of trailing zeros ends in 1. The coefficient $2p_ip_j$ at $i+j$ forces the stripped $p_i$ to end in 7. Its square ends in 9 after stripping and cannot occupy degree $2i$ alone. All other exponents except $j$ are below $i$, so a product involving $p_jp_{2i-j}$ must contribute, forcing $j\le2i\le8$. Thus degrees up to 8 cover the three-, four- and five-term cases.

Lift the unknown $p_i$ one decimal digit at a time. From residues modulo $10^k$, append each possible admissible digit and test digit $k$ of every square coefficient. Reading the new coefficients from degree 2 upwards, the only occurrence of the newly introduced $p_i$ at degree $i$ is $2Ap_i$. Check the higher products once the whole input layer is fixed. The table counts complete surviving residue tuples. Allowing zero as a leading coefficient includes smaller degrees.

| Maximum degree | 1 digit | 2 digits | 3 digits | 4 digits | 5 digits | 6 digits |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 1 | 1 | 0 | | | |
| 4 | 1 | 1 | 0 | | | |
| 8 | 1 | 5 | 5 | 20 | 11 | 0 |

For the reciprocal quartic $A+Bz+Cz^2+Bz^3+Az^4$ there is a direct certificate. Put $c=C\bmod10$. The units digit of $B^2+2AC$ forces $c=1$ or 4. For $c=1$, $2B(A+C)$ at degree 3 ends in 8. For $c=4$, $2A^2+2B^2+C^2$ at degree 4 ends in 6. Both are impossible.

## Deciding whether a given step can be completed

For fixed $p_1,\ldots,p_{n-1}$, put $T=\sum_{i=1}^{n-1}p_i p_{n-i}$. We need an admissible $C$ with $T+2142C$ admissible. Start at carry $t=T$. For $d\in D$ with $(t+2142d)\bmod10\in D$, move to $\lfloor(t+2142d)/10\rfloor$. A path to zero is equivalent to a finite completion $C$, allowing leading zero input digits to flush the last carry.

Each residue $t\bmod10$ permits an input. For $t>1666$ all edges decrease strictly. For $0\le t\le1666$ the range is invariant because $2142\cdot7=14994=9\cdot1666$. A reverse search from zero in this range gives 1659 states finishing in at most 19 steps. The other eight are

$$
 238,\ 245,\ 308,\ 315,\ 938,\ 945,\ 1008,\ 1015.
$$

They are exactly $238+7W$, where $W$ has at most three digits, all 0 or 1. Such a state permits only input 1, leading to $238+7\lfloor W/10\rfloor$ and eventually the self-loop at 238. The same proof excludes $T=238+7W$ for any length of such $W$. For the quadratic coefficient itself we can take $p_2=1170471$, obtaining $B^2+2142p_2=4717747171$.

## An infinite formal series

The following infinite series, like every nonpolynomial series with the same digit property, is transcendental over $\mathbb C(z)$. [Proof using leading digits and algebraic functions](./A136863-algebraic-series.md)

Fix $J=2B^2=4421196578$. The exact decision procedure above verifies finite completions for all 1667 integers $J+c,\ 0\le c\le1666$. This single certificate allows the following induction to continue indefinitely.

Suppose through degree $n\ge2$ the square coefficients up to $n$ are admissible. Write $Q_n=[z^n]P^2$ and $T=[z^{n+1}](\sum_{i=0}^n p_i z^i)^2$. Choose $10^m>\max(p_n,Q_n,T)$. Modify the last coefficient to $p_n+B10^m$. The two decimal blocks are disjoint. Now $Q_n$ gains the admissible high block $2AB10^m$, lower coefficients stay fixed, and the known part at degree $n+1$ becomes $T+J10^m$ from the two copies of the product $p_1p_n$.

Apply any $m$ successful steps starting at $T$; a choice is always available. The carry $c$ satisfies

$$
 c\le\lfloor T/10^m+1666(1-10^{-m})\rfloor\le1666.
$$

The preassigned higher part $J$ now gives state $J+c$, which can reach zero. Concatenating the input digits produces $p_{n+1}$ with admissible new square coefficient. On the following step a high $B$ is added to this coefficient of $P$, making its final value positive. Every coefficient is modified just once when it is the last one, giving a well-defined $P\in\mathbb N[[z]]$.

For any fixed checking depth $n$, set $F(z)=\sum_{i=0}^np_i z^i$. The reciprocal polynomial $F(z)+z^{2n+1}F(1/z)$ has admissible coefficients and its square has admissible first and last $n+1$ coefficients. Its middle square coefficients remain unchecked. Only a finite polynomial for which *all* square coefficients are admissible yields a new integer solution after substitution of a sufficiently large power of ten for $z$.

Run the [Python verifier](./a136863_polynomial.py) to reproduce the three lifting rows, the eight unsuccessful states and the certificates for all $J+c$. [OEIS A136863](https://oeis.org/A136863)
