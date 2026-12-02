# Coefficient blocks of arbitrary size in A136863

Call an integer admissible if its decimal digits lie in $D=\{0,1,4,7\}$. Let $P(z)=\sum_{i\in S} C_i z^i$ be a finite polynomial with positive admissible coefficients on its support, whose square also has admissible coefficients. Then $P(10^k)$ solves the integer problem for every sufficiently large $k$. Conversely, if all coefficients of $P,P^2$ are less than $10^k$, the base-$10^k$ blocks do not carry into each other, and an integer solution $P(10^k)$ requires each coefficient to be admissible. The blocks can have arbitrarily many digits and arbitrarily separated exponents.

For positive $X$ write $\nu(X)$ for its number of trailing zeros, $\bar X=X/10^{\nu(X)}$ and $u(X)=\bar X\bmod10$. In general $\nu$ need not be additive on products. For the blocks here, $u(C_i)\in\{1,4,7\}$, and neither $u(C_i)u(C_j)$ nor $2u(C_i)u(C_j)$ is divisible by 10. Thus their respective products have exactly $\nu(C_i)+\nu(C_j)$ trailing zeros. If two summands have different numbers of trailing zeros, the first nonzero digit of their sum comes from the one with fewer.

## No four-block polynomial

**Theorem 1.** There is no such $P$ with exactly four nonzero coefficients.

Factor out the lowest power and write $P=A+Bz^i+Cz^j+Dz^h$, $0<i<j<h$, where $D$ in this formula denotes the fourth block. From $A^2,D^2$ we obtain $u(A)=u(D)=1$; from $2AB,2CD$, $u(B)=u(C)=7$.

The lowest nonzero digit of $B^2$ is 9. Thus $B^2$ cannot be the only contribution at $2i$, and the only alternative pairing is $0+2i$, so $2i\in\{j,h\}$. Reversing the exponent order gives $2j-h\in\{0,i\}$. If $2i=j$, then $h=3i$ or $4i$; if $2i=h$, then $j=3i/2$. Up to scaling, the only supports are

$$
 \{0,1,2,3\},\quad\{0,1,2,4\},\quad\{0,2,3,4\}.
$$

For the last two, only $2BC$ contributes at $i+j$, ending in 8 after stripping zeros.

In the equally spaced case the three middle coefficients are $B^2+2AC,\ 2AD+2BC,\ C^2+2BD$. Let $(a,b,c,d)=(\nu(A),\nu(B),\nu(C),\nu(D))$. The summands of the middle one have final nonzero digits 2 and 8, forcing $a+d=b+c$. The first coefficient has summands ending in 9 and 4. If $2b<a+c$ the sum ends in 9 after stripping; equality gives digit $9+4\equiv3\pmod{10}$. Hence $2b>a+c$. The last coefficient likewise gives $2c>b+d$. Adding yields $b+c>a+d$, a contradiction.

## Three blocks have identical ends after stripping zeros

**Theorem 2.** For three nonzero coefficients, their exponents are in arithmetic progression, as are their numbers of trailing zeros. After stripping, the two end blocks are the same integer $A$. The stripped middle block $B$ must make $A,B,A^2,2AB,B^2+2A^2$ admissible. For fixed $A$ there is at most one such $B$. The cases $A=1,1071$ are treated in [the block-family analysis](./A136863-block-families.md).

Write the coefficients as $U,V,W$. The end squares and neighboring products force $u(U)=u(W)=1,\ u(V)=7$. Unless the exponents are equally spaced, $V^2$ stands alone and ends in 9 after stripping. In $V^2+2UW$, the final nonzero digits 9 and 2 force $2\nu(V)=\nu(U)+\nu(W)$. With $A=\bar U,B=\bar V,C=\bar W$, division by the respective powers of ten leaves the admissible coefficients

$$
 A^2,\quad 2AB,\quad B^2+2AC,\quad 2BC,\quad C^2 .
$$

If $A\ne C$, write $j\ge1$ for the first unequal digit from the low end and $\delta$ for its difference, padding by zeros. Then $|\delta|\in\{1,3,4,6,7\}$. The digit difference of two admissible integers agreeing in all lower digits cannot be 2 or 8 modulo 10, because $D-D$ omits 2, 5 and 8 modulo 10. As $A+C\equiv2\pmod{10}$, the difference at $j$ in $A^2-C^2$ is $2\delta\bmod10$, leaving $|\delta|=3$ or 7. But the difference at $j$ in $2AB-2BC$ is $4\delta\bmod10$, now 2 or 8. Thus $A=C$.

If distinct $B,B'$ worked for one $A$, both would end in 7. Comparing $2AB,2AB'$ at their first differing input position gives $2\delta$, and comparing $B^2+2A^2,B'^2+2A^2$ gives $4\delta$. The same contradiction proves uniqueness. More generally a common middle block $B$ corresponds to at most one $A$ ending in 1 with admissible $A^2,2AB$. A two-leading-digit argument now excludes the symmetric case entirely. [Complete three-block proof and interval table](./A136863-three-block-obstruction.md)

## Unique sums and the lower convex hull for arbitrary support

Make a graph on $S$. Join distinct $i,j$ when $i+j$ has just the one unordered representation $\{i,j\}$ in $S$. Mark $i$ as a unique-square vertex when $2i$ has only the representation $i+i$.

**Theorem 3.** Each edge joins a block ending in 1 after stripping to one ending in 7. Each unique-square vertex ends in 1. Thus the graph is bipartite, and no odd-length path joins two unique-square vertices.

Indeed $2uv\bmod10$, for $u,v\in\{1,4,7\}$, is admissible only when $\{u,v\}=\{1,7\}$. A unique square permits only $u=1$. If a vertex ending in 7 has two unique-square neighbors, the comparison in Theorem 2 shows that the two neighboring blocks coincide after stripping zeros.

Now form the lower convex hull of $\{(i,\nu(C_i)):i\in S\}$, using the whole segment as a lower edge if the points are collinear. On any nonvertical lower edge, use the final nonzero digits at its support points as polynomial coefficients at the corresponding exponents, obtaining $F(z)$. **Each coefficient of $F^2$ modulo 10 belongs to $D$.** Indeed, if the supporting line is $v=mi+b$, a pair of edge points with exponent sum $j$ contributes with exactly $mj+2b$ trailing zeros. Every representation using an off-edge point has strictly more. The digit at that position is $[z^j]F^2\bmod10$, including the permissible residue zero.

Both endpoints of each edge must therefore carry digit 1. With no interior point their cross product would give 2. With one interior point its digit is 7, and it must be the geometric midpoint to avoid an isolated square digit 9. With two interior points the three support patterns from Theorem 1 apply. The two unequal patterns give 8; the equally spaced pattern requires digits $1,7,7,1$, giving $7^2+2\cdot1\cdot7\equiv3\pmod{10}$. Thus each lower edge either has exactly three equally spaced support points labeled $1,7,1$, or has at least five support points.

These conditions allow arbitrarily many blocks. To apply a coefficient-block result to an actual decimal input one must establish that its square coefficients occupy disjoint decimal positions; this need not hold for general inputs.

## Descent for actual integers

Let $x=\sum_{i\in S}d_i10^i$ be stripped of trailing zeros with $s=|S|$ nonzero digits. Choose $L\ge2$ with $10^L>49s/9$. Let

$$
 V_L(S)=\{f:S\longrightarrow\mathbb R:
 f(i)+f(j)=f(u)+f(v)\ \text{whenever }|(i+j)-(u+v)|\le L\}.
$$

Repeated indices in a pair are allowed, and all constant functions belong to the space.

**Theorem 4.** If $x,x^2$ are admissible and $\dim V_L(S)\ge3$, a proper subset of the nonzero digits gives a smaller admissible integer whose square is admissible and whose normalized value is neither 1 nor 1071. Consequently a least normalized counterexample must have $\dim V_L(S)\le2$, so at least $s-2$ near-sum constraints must be linearly independent.

**Separate the square.** For $U=S+S$, write $c_t=\sum_{i+j=t}d_i d_j$ over ordered pairs. The first index determines the second, giving $0<c_t\le49s$ for $t\in U$. Sort $U$ and join neighboring exponents whose difference is at most $L$. For a maximal group $C$ with smallest and largest exponents $r,t$, its contribution $Z_C=\sum_{u\in C}c_u10^u$ is divisible by $10^r$ and

$$
 0<Z_C\le49s\sum_{u=0}^t10^u< (49s/9)10^{t+1}<10^{t+L+1}.
$$

The next group starts at or above $t+L+1$. The groups therefore occupy disjoint decimal positions even after carrying. Each $Z_C$, and any sum of whole groups, has digits in $D$. Equivalently, the incoming carry is at most $49s/9$, exhausted by $L$ columns with no raw contribution.

**Select a smaller solution.** Choose $f,g\in V_L(S)$ with $1,f,g$ linearly independent. Label $i\in S$ by $p_i=(f(i),g(i))$. The points cannot be collinear, since an affine line would give a dependence, even if some labels repeat. Choose a convex hull edge and a linear functional $\lambda$ maximized on it, with maximum $M$. Let $T=\{i:\lambda(p_i)=M\}$. The edge has two distinct endpoints and at least one label lies off it, so $T$ is proper and contains two distinct labels.

A contribution from $i,j\in T$ has weight $2M$. The defining relations for $V_L(S)$ preserve this weight between representations of one exponent and across adjacent exponents in its group. Every contribution in that group has weight $2M$, and both individual weights must equal $M$. Thus the groups meeting $T\times T$ contain only pairs from $T\times T$. In particular,

$$
 y=\sum_{i\in T}d_i10^i,\qquad
 y^2=\sum_{C\ {\rm meeting}\ T\times T}Z_C .
$$

This gives $0<y<x$ with $y,y^2$ admissible.

Since $T$ contains at least two exponents, the normalized $y$ is not 1. If it were 1071, then $T=\{e,e+1,e+3\}$. Any two support indices $i,j$ at distance at most $L$ have the same label: compare $i+h$ and $j+h$ for any $h\in S$. Since $L\ge2$, all three labels would coincide, contrary to the two distinct endpoints. This proves descent, and stripping trailing zeros can only reduce $y$.

**Generating a family from an integer.** Even if $\dim V_L(S)=2$, any nonconstant weight yields a parameterized polynomial. The constraint matrix has integer entries, so choose a nonconstant rational weight and clear denominators, then translate to obtain a nonnegative integer weight $f$ with minimum zero. Put

$$
 C_u=\sum_{f(i)=u}d_i10^i,\qquad P(z)=\sum_u C_u z^u .
$$

Each $C_u$ selects digits of the original input. In $P^2$, the coefficient at $w$ is exactly a sum of whole groups with weight sum $w$. Hence $P,P^2$ have admissible coefficients, $P(1)=x$, and $P$ has at least two terms. For sufficiently large $m$, $P(10^m)$ is an integer solution. Its trailing-zero count eventually stabilizes because weight zero is present, while its highest exponent tends to infinity. Thus there are infinitely many distinct normalized solutions under this condition. A putative counterexample with only constant weights or exactly one independent nonconstant direction has not been excluded.

## Minimal supports for abstract polynomial patterns

If a nontrivial positive-coefficient pattern exists, choose one with the fewest nonzero blocks. Every real $f$ on its support which preserves all exact sum relations must then be affine in the exponent. More precisely, if $f(i)+f(j)=f(u)+f(v)$ whenever $i+j=u+v$, then $f(i)=\alpha i+\beta$.

Otherwise the points $(i,f(i))$ have a two-dimensional convex hull. The support subset $T$ on an exposed edge is proper and contains at least two distinct indices. All representations of an exponent sum have the same vector sum. If one has both points on the edge, every representation does. Thus every nonzero square coefficient of $\sum_{i\in T}C_i z^i$ equals the corresponding complete coefficient of $P^2$. This gives a nontrivial pattern with fewer blocks, a contradiction. Here the sum relations are exact, whereas the descent for actual integers uses a positive width $L$.

The abstract graph alone cannot exclude further even-length paths. In any bipartite graph whose forced-square vertices lie on one side in each component, label that side by blocks 1 and the other by blocks 7. Every specified square equals 1 and every specified unique cross product equals 14, including their high digits. Further restrictions must use multiply represented sums or additional information on actual block values.

There is a further graph test when leading digits are specified. Move the decimal point after the first two digits of every positive block, appending a zero on the right for a single-digit block. If the first two digits represent $p$, the scaled number is in $[p,p+7/9]$. Let $H(N)$ be the least admissible integer at least $N$. Admissibility of $2XY$, for blocks with prefixes $p,q$, requires

$$
 81H(2pq)\le2(9p+7)(9q+7),
$$

because the scaled product lies in $[2pq,2(p+7/9)(q+7/9)]$ and its integer part is admissible. The following pairs pass this necessary test for a unique cross product.

| $p$ | Possible $q$ |
|---|---|
| 10 | 47, 70, 71 |
| 11 | 17, 44, 47, 74, 77 |
| 14 | 14, 17, 40, 41, 47 |
| 17 | 11, 14, 40, 41 |
| 40 | 14, 17 |
| 41 | 14, 17 |
| 44 | 11, 44, 47 |
| 47 | 10, 11, 14, 44, 47, 74, 77 |
| 70 | 10, 70, 71, 74, 77 |
| 71 | 10, 70, 71, 74, 77 |
| 74 | 11, 47, 70, 71, 74, 77 |
| 77 | 11, 47, 70, 71, 74 |

A unique-square vertex also satisfies $81H(p^2)\le(9p+7)^2$, leaving only prefixes 10 and 41. Their neighbor sets are disjoint, so these different prefixes cannot be the endpoints of a two-edge path between such vertices. When both full end squares are admissible, the earlier low-digit comparison proves the stronger equality of the entire stripped blocks.
