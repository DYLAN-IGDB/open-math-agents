# Decomposing semimagic matrices over the field of three elements

On August 11, 2025, Gerry Myerson asked the following question. Let $A$ be an n-by-n matrix over the field of three elements, with all row and column sums equal. If $\beta(A)$ is the minimum number of terms in a linear combination of permutation matrices equal to $A$, does $\beta(A)\le\lceil 3n/2\rceil$ always hold? The answer is yes. Throughout, the allowed nonzero coefficients are $+1,-1$. [Myerson's third question](https://mathoverflow.net/a/499014)

## Two decomposition lemmas

**Rounding lemma.** Assign each cell a color and a fraction $F_{ij}\in[0,1]$. Suppose every row sum and every column sum is integral, allowing these sums to vary. All entries can be rounded simultaneously to $0,1$, preserving each row sum and column sum. For every color, in each row or column the resulting count lies between the floor and ceiling of its original fractional sum. Entries already integral may be fixed.

**Proof.** Build a directed network. For cell $(i,j)$ route flow from row $i$ to the node for row $i$ and the cell's color, then to the node for column $j$ and the same color, and finally to column $j$. The central edge for each cell has capacity interval $[0,1]$. If its value is integral, both bounds may be fixed to that value. For each edge aggregating a color, use as bounds the floor and ceiling of its original total flow. The original matrix $F$ is a feasible flow with the prescribed integral row supplies and column demands. In the graph of edges carrying nonintegral flow, a vertex of positive degree must meet at least two such edges, since otherwise its net flow could not be integral. Hence there is an undirected cycle. Traverse it, increasing the flow on forward edges and decreasing the flow on backward edges until some edge first reaches an integer. Integral bounds ensure feasibility, and the number of nonintegral edges decreases. Iteration proves the claim. ∎

**Integer lifting lemma.** Suppose $Z$ is an integer representative of $A$, all of its integer row and column sums are $t$, and the absolute values of its negative entries sum to at most $d$ in each row and each column. Then $\beta(A)\le 2d+t$ for any such integer $d\ge0$.

**Proof.** Write $Z=P-N$, taking $P,N$ to be the positive part and the absolute negative part, respectively. To bring each row and column sum of $N$ up to $d$, the row deficits and column deficits have equal totals. There is a nonnegative integer matrix $C$ with these margins. Repeatedly pair a deficient row and a deficient column and fill their intersection by the smaller deficit. Now $N+C$ has common sum $d$, and $P+C$ has common sum $d+t$. Any nonnegative integer matrix with common row and column sum $k>0$ decomposes into $k$ permutation matrices. Interpret it as a $k$-regular bipartite multigraph. A set of row vertices S sends out $k|S|$ edges and hence has at least $|S|$ neighbors. Hall's theorem yields a perfect matching, and removing it gives the result by induction. For $k=0$ take the empty sum. Subtract the two decompositions and reduce modulo three. ∎

## Common sum zero

In any row or column let $x,y,z$ be the numbers of entries $1,2,0$, respectively. Initially represent each entry by $a=0,1,2$ and put $F=a/3$. The row and column sums $b=(x+2y)/3$ are integers. Color the cells by the original residue and apply the rounding lemma. Denote the rounded $0,1$ entries by $E$. Set $Z=a-3E$. All integer row and column sums of $Z$ are zero.

Fix a row or column and let $f$ count its selected ($E=1$) entries of type $1$. Zero cells already have $F$ equal to zero and remain fixed. The sum of the absolute negative entries is $2f+(b-f)=b+f$, with $f\le\lceil x/3\rceil$. Therefore

$$
b+f\le\left\lceil\frac{2(x+y)}3\right\rceil
     \le\left\lceil\frac{2n}3\right\rceil .
$$

The integer lifting lemma gives $\beta(A)\le 2\lceil 2n/3\rceil$.

## Nonzero common sum

Negation preserves $\beta$, so it suffices to consider common sum $1$. Temporarily forbid each zero cell that is the only zero of its row or of its column. The bipartite graph of allowed cells has a perfect matching. Indeed, every row and column contains a nonzero entry, so there are no isolated vertices. A completely forbidden $2\times2$ rectangle is also impossible, since each of its zeros would appear in a row and a column each containing at least two zeros. If Hall's condition failed, there would be a completely forbidden rectangle $R\times C$ with $|R|+|C|>n$. A side of size one would give an isolated vertex, and two sides of size at least two would give the forbidden rectangle just excluded.

Let $M$ be the $0,1$ matrix of this matching. Assign entries of types $1,2,0$ the respective integer representatives $u=1,2,3$ and set

$$
F=(u-M)/3,\qquad Z=u-3E,
$$

where $E$ is obtained by applying the rounding lemma to $F$ using residue classes as colors. Every entry has $F\in[0,1]$, and the fractional sum of each row or column is an integer $b=(x+2y+3z-1)/3$. Therefore all integer row and column sums of $Z$ are 1.

Let $f$ count selected entries of type $1$ and let $k$ count **unselected** zero cells. Rounding gives $f\le\lceil x/3\rceil$. The sum of the unselected fractional shares on zero cells equals the number of matched zero cells in that row or column divided by 3, so $k\le1$. If $z\le1$, the matching avoids all its zero cells, giving $k=0$. The number of selected entries of type $2$ is $b-f-(z-k)$. The sum of the absolute negative entries is thus at most

$$
\begin{aligned}
2f+b-f-(z-k)
 &= (x+2y-1)/3+f+k\\
 &\le \left\lceil\frac{2(n-z)-1}{3}\right\rceil
          +\mathbf{1}_{z\ge2}
 \le \left\lceil\frac{2n-1}{3}\right\rceil .
\end{aligned}
$$

For the last inequality, if $z\ge2$, the numerator decreases by at least 4, offsetting the extra 1. The integer lifting lemma gives $\beta(A)\le 2\lceil(2n-1)/3\rceil+1$.

## Small orders and the order-four proof

When $n$ increases by 6, each derived bound increases by 8 while the target increases by 9. Substitution of $n=1,\ldots,6$ gives the table. Every entry exceeding the target does so by only 1, so the target holds automatically for $n\ge7$.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| Bound for common sum zero | 2 | 4 | 4 | 6 | 8 | 8 |
| Bound for nonzero common sum | 3 | 3 | 5 | 7 | 7 | 9 |
| Target $\lceil3n/2\rceil$ | 2 | 3 | 5 | 6 | 8 | 9 |

Order one requires at most one term. Every order-two semimagic matrix has the form $\bigl(\begin{smallmatrix}a&b\\b&a\end{smallmatrix}\bigr)$ and requires at most two terms. Only order four with common sum 1 remains. Negation handles common sum 2.

At order four assign cells of types $1,2$ capacities 2 and 1, respectively. A zero cell has capacity 0 if it is the unique zero of its row or column, and capacity 2 otherwise. First construct a nonnegative integer matrix $M$ respecting the capacities and having every row and column sum equal to 2. Supply 2 from the source to each of the four rows and send 2 from each of the four columns to the sink. Use the given cell capacities. By max-flow min-cut and integrality, the required matrix exists exactly when every row set $R$ and column set $C$ satisfy

$$
\operatorname{cap}(R\times C)\ge 2(|R|+|C|-4).
$$

This cut places the rows in $R$ and the columns outside $C$ on the source side. If one side is full, sum over individual rows or columns. The nonzero cells alone have capacity $2x+y\ge2$ on each line, as the five types in the table below show. With neither side full, the right side is positive only for $2\times3,3\times2,3\times3$. In the graph of forbidden zeros every edge has an endpoint of degree one, so every nontrivial component is a star. A $2\times3$ rectangle has at least two allowed cells, since otherwise it contains a completely forbidden $2\times2$ rectangle. A $3\times3$ rectangle has at most four forbidden cells. A forest of stars with five edges on six vertices would have to be a single star, whereas each vertex has degree at most three in this rectangle. The respective capacity lower bounds are 2, 2 and 5, sufficient for the cuts.

Now take representatives $u=1,2,0$ and put $F=(u+M)/3$. The capacities ensure $0\le F\le1$. In a row or column the sum of $F$ is an integer $b=(x+2y+2)/3$. Round as before to obtain $E$ and set $Z=u-3E$, whose integer margins are $-2$. Write $f_1,f_2,f_0$ for the numbers selected in the three types, so $f_1+f_2+f_0=b$. The possible row or column types, and the sums of the positive entries, follow from $x+y+z=4,\ x+2y\equiv1\pmod3$.

| $(x,y,z)$ | $b$ | Sum of the positive entries and its bound |
|---|---:|---|
| $(0,2,2)$ | 2 | $2(2-f_2)=2f_0\le2$. The fractional sum on zero cells is at most $\sum M/3=2/3$, giving $f_0\le1$. |
| $(1,0,3)$ | 1 | $1-f_1\le1$. |
| $(1,3,0)$ | 3 | $1-f_1+2(3-f_2)=1+f_1\le2$. |
| $(2,1,1)$ | 2 | The unique zero cell has capacity zero, so $f_0=0$. The positive sum is $2-f_1+2(1-f_2)=f_1\le2$. |
| $(4,0,0)$ | 2 | $4-f_1=2$. |

Thus the positive entries sum to at most 2, and the absolute negative entries sum to at most 4 on each line. The integer lifting lemma with $t=-2,d=4$ gives $\beta(A)\le6$, completing the proof for every order. ∎

## Independent enumeration at order four

An order-four semimagic matrix is determined by the nine residues in its upper-left $3\times3$ block and its common sum. Complete the last cells of the first three rows and columns using that sum. The two values computed for the bottom-right cell agree, so all $3^{10}$ coordinate vectors are valid. Enumerate these vectors in breadth-first order from zero, adding or subtracting one of the 24 permutation matrices at each step. The numbers at distances $0,1,\ldots,6$ are respectively $1,48,996,10400,37540,10016,48$, totaling $59049=3^{10}$. This confirms independently that at most six terms suffice. Run `python myerson_f3_check.py` to reproduce the enumeration. [Independent verifier](./myerson_f3_check.py)
