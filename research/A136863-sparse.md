# Classification with at most seven nonzero input digits

If $x,x^2$ use only $\{0,1,4,7\}$ and $x$ has at most seven nonzero digits, then $x=0$, $10^j$, or $1071\cdot10^j$ ($j\ge0$). Zeros may occur at arbitrary positions. Removing trailing zeros preserves admissibility. A normalized positive solution has units digit 1, since 4 and 7 square to final digits 6 and 9. Conversely $1071^2=1147041$. Robert Israel reports testing inputs up to $10^{30}$; the project's earlier reduction required four nonzero digits in any additional normalized solution. The present bound is eight. Publication priority has not been established. [OEIS](https://oeis.org/A136863) · [Earlier reduction](https://github.com/lefttosolve2/open-math-agents/blob/main/reductions/oeis-a136863.R1.lean)

## A finite representative for each exponent pattern

Write $s=k+1$, $1\le k\le6$, with exponents $0=e_0<\cdots<e_k$ and digits $d_i\in\{1,4,7\}$, $d_0=1$. Each event is a sum $e_i+e_j$; combine the contributions $d_i d_j$ of all ordered pairs in the same column. Specifying $i$ determines at most one $j$, so a raw coefficient is at most $49s$. The recurrence $u'=\lfloor(u+c)/10\rfloor$ from carry zero gives $u\le49s/9<100$. Two consecutive empty columns exhaust every carry.

Fix the digits, the ordering of labeled events including ties, and record the distance between consecutive distinct events as 1, 2 or at least 3. These data determine the nonzero digits of the square in order: any extra empty columns at a distance exceeding 3 occur after extinction of the carry. The final carry is emitted normally. It remains to bound the size of a representative of each realizable pattern.

The pattern defines a closed polyhedron $P=\{e:Ae\le b\}$ in $\mathbb R^k$, using equalities for ties and distances 1 or 2, lower bounds for distances at least 3, and $e_i-e_{i-1}\ge1$. Replace equalities by paired inequalities; $|b_i|\le3$.

1. For coordinate vectors $u_i$ and $u_0=0$, every event-difference row is a sum of two rows of the form $u_i-u_j$. Exponent differences need one such row. A matrix of these elementary rows has minors in $\{0,\pm1\}$: expand along a row with at most one nonzero entry, or every row has a $+1$ and $-1$, giving column dependence. By multilinearity every order-$r$ minor of $A$ has modulus at most $2^r$.
2. The nonnegative orthant contains $P$, so $P$ is pointed. Cramer's rule on $k$ independent tight rows at a vertex, expanding the numerator along the constants, bounds every coordinate by $3k2^{k-1}$; a nonzero integral denominator has modulus at least 1.
3. Every extreme ray has a nonnegative integral direction with coordinates at most $2^{k-1}$, by signed cofactors of $k-1$ independent tight homogeneous rows, oriented along the ray.
4. Write an integer point as $v+\sum_i\lambda_i r_i$ with $v$ a convex combination of vertices and $\lambda_i\ge0$; conic Carathéodory requires at most $k$ rays. Subtract $\sum_i\lfloor\lambda_i\rfloor r_i$. This remains an integer point of $P$, with all coordinates at most $4k2^{k-1}$.

Thus every successful pattern has $e_k\le4k2^{k-1}$ in some representative. The same reasoning works through $s=17$. The Python calculation covers $s\le5$ and the C++ calculation $s\le7$. [Python verifier](./a136863_sparse.py) · [C++ verifier](./a136863_sparse.cpp)

## Exhaustive calculation

For a selected low part $v$, let $j$ be the lowest forbidden digit of $v^2$. A new nonzero position must be at most $j$. Adding $d10^p$, $p\ge1$, changes square digit $p$ by $2d\bmod10$, since $v\equiv1\bmod10$ and $2p>p$. If this digit remains forbidden, no higher input can fix it. Each completed candidate is checked against its whole square. For two through four nonzero digits, a separate direct loop over all positions and digits checks the pruning.

| Nonzero digits | Highest representative exponent bound | Completed candidates in Python | Successful representatives |
|---:|---:|---:|---|
| 2 | 4 | 4 | none |
| 3 | 16 | 58 | 1071 |
| 4 | 48 | 3673 | none |
| 5 | 128 | 1127225 | none |

The successful representative 1071 cannot stand for a longer input: its consecutive events $0,e_1,2e_1,e_2$ have distances exactly 1, forcing $e_1=1,e_2=3$. The normalized one-digit solution is 1.

## Determining the final position

Write a normalized solution as $v+d10^h$ with at least two input digits. Leading 7 would put $\lfloor x^2/10^{2h}\rfloor$ between 49 and 60, all forbidden, so $d=1$ or 4. For $D=\{0,1,4,7\}$, neither $D+2$ nor $D+8$ meets $D$ modulo 10. Below $h$ the square is unchanged, while at $h$ its digit increases by $2d$ modulo 10. Therefore the first forbidden digit of $v^2$ is exactly at the removed highest position. This applies for any number of nonzero digits.

The C++ verifier sorts sparse convolution columns and propagates ordinary decimal carries. At the final step it tries only 1 and 4 at the forced position. Compile with **g++ -O3 -std=c++17 a136863_sparse.cpp -o /tmp/a136863_sparse**, then run the binary with the desired nonzero count as argument. For $s=2,\ldots,5$ the answers match Python. For $s=6$ the bound is 320; 49,413,868 five-digit prefixes and 49,382,071 completed candidates yielded no solution. One single-core run took about 2.6 seconds. The two programs use different final-step pruning.

## Seven nonzero digits

Fix the first two nonzero positions as $0,a$, with digits 1 and 7 since $2d_a\bmod10$ must be legal. Subsequent search may fill positions out of order. Given the chosen part $v$, its first bad square digit $j$, and the as yet unchosen part $w$, some raw event of $2vw+w^2$ must lie in $[\max(0,j-3),j]$. To see this, add these raw coefficients to the normalized digits of $v^2$. The new contribution per column is at most $49s$, hence carry is at most $(49s+9)/9$, an integer at most 39 for $s\le7$. With no new event in the window the preceding legal digits (at most 7) reduce this to at most 4, then 1, then 0. Digit $j$ cannot change. At the units end one starts directly with carry zero.

For each window column $c$, enumerate a new position $c-u$ for any occupied position $u$, a diagonal $c/2$ if integral, and pairs of distinct new positions $p<q$ with $p+q=c$. New positions are empty, above $a$ and within the representative bound. Try all three nonzero digits. If a member of a new pair already has a one-position branch, that branch includes every completion containing both. When the current square is admissible but more digits are required, try every permissible new position. Induction on the remaining number of digits proves completeness.

For $s=7$, the bound is 768. Running the binary with argument 7 visited 23,709,589 partial states and checked 821,148,261 terminal branches, with no solutions. Different orders can reach the same input. Invoking it with arguments **6 320 conflict** gives an independent six-digit check with 4,817,754 terminal tests, again empty. These are single-threaded integer certificates. The mathematical reduction and exhaustive programs have not been checked in Lean.
