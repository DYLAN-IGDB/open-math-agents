# How many product pairs in an admissible square must be close?

Suppose the decimal digits of $x>0$ and $x^2$ belong to $D=\{0,1,4,7\}$. Write $d_i$ for the input digit at position $i$, with the units at zero. Let $s$ count nonzero digits and $W$ be their sum. Each unordered pair $p=(i,j)$ of nonzero positions, $i\le j$, contributes to column $r=i+j$. Its weight is $d_i^2$ for $i=j$ and $2d_i d_j$ otherwise. The following counts are of pairs, each counted at most once.

**Theorem.** Let $u,v$ count digits 1 and 7, respectively.

1. At least $\binom{s+1}{2}-u-uv-W^2/900$, hence at least $(44/225)s^2-1/4$, pairs have another pair in column $r-2,r-1$, or $r$.
2. At least $\binom{s}{2}-uv-W^2/180$, hence at least $(5/36)s^2-s/2$, pairs have another pair in column $r-1,r$, or $r+1$.

These bounds allow arbitrary length and arbitrary leading and trailing digits. The first looks only backwards or in the same column. The second uses a radius of one.

**Total carry.** Let $C_j=\sum_{i+k=j}d_i d_k$ be the raw column sum, $c_j$ the incoming carry, and $e_j$ the output digit. Summing $10c_{j+1}=C_j+c_j-e_j$, using $c_0=0$, eventual vanishing, and $\sum C_j=W^2$, gives
$$
 9\sum_jc_j=W^2-\sum_j e_j\le W^2.
$$

**First bound.** The possible weights are $1,16,49$ on the diagonal and $2,8,14,32,56,98$ off it. Only 1 and 14 have allowed units. Suppose the weight is neither, and there is no other pair in $[r-2,r]$. Column $r$ must receive $c_r\ge1$. This is impossible if $r<2$. Otherwise two empty preceding columns give $c_r=\lfloor c_{r-2}/100\rfloor$, hence $c_{r-2}\ge100$. The isolated pairs have distinct columns, so the total-carry bound allows at most $W^2/900$ of them. Exactly $u+uv$ pairs have weights 1 or 14. Subtraction from $\binom{s+1}{2}$ gives the first estimate. Use $u(v+1)\le(s+1)^2/4$ and $W\le7s$ for the simpler form.

**Second bound.** Consider off-diagonal pairs and remove the $uv$ of weight 14. For each remaining $w=2,8,32,56,98$, the last two digits of both $w$ and $w+1$ include a forbidden digit, with a leading zero supplied if needed. If there is no other pair in $[r-1,r+1]$, the two output digits starting at $r$ represent $(w+c_r)\bmod100$. Thus $c_r\ge2$, and the empty preceding column forces $c_{r-1}\ge20$. Distinct isolated pairs again use distinct carries, giving at most $W^2/180$ exceptions. Finally $v\le s-u$ and $W\le7s-6u$, and
$$
 \frac{s(s-1)}2-u(s-u)-\frac{(7s-6u)^2}{180}
 =\frac{5s^2}{36}-\frac{s}{2}+\frac45\left(u-\frac{s}{3}\right)^2 .
$$
Dropping the last square completes the proof.

Dense supports can meet both lower bounds through many products in identical or neighboring columns. The bounds alone do not control the actual weights and directions of carries at these encounters. [Original problem](https://oeis.org/A136863)
