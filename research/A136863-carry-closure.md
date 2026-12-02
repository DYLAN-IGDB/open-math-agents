# How actual carries connect the digit positions of a least counterexample

Suppose $x$ has nonzero units and both $x,x^2$ use $D=\{0,1,4,7\}$. If there is a solution other than 1 and 1071, let $x$ be the least such normalized solution. No restriction is imposed on its ends, gaps, length or number of nonzero digits. [Original problem](https://oeis.org/A136863)

**Theorem 1.** Start with any nonempty set of nonzero input positions and apply the closure rule below. Its closure is the entire support, a single digit 1, or the three digits forming $1071\cdot10^q$ at their original positions. In particular a digit 4, two sevens, or two positions more than three places apart generate the entire support.

**Theorem 2.** Assign a real weight to each nonzero input position. Require all unordered pairs within each carry segment to have the same sum of endpoint weights. For a least counterexample the space of such weights has dimension at most two, including the one-dimensional space of constant weights. For *any* admissible integer, a nonconstant admissible weighting yields infinitely many distinct normalized admissible integers.

## Carry segments and deletion

Let $S=\{i:d_i\ne0\}$ and $C_r=\sum_{i+j=r}d_i d_j$, counting ordered pairs. Write $c_0=0,\ c_{r+1}=\lfloor(C_r+c_r)/10\rfloor$. List columns with $C_r>0$ in order. Connect consecutive columns $r<s$ in this list if $c_s>0$; empty raw columns may intervene. The connected components are the carry segments.

Each segment starts with zero incoming carry and has written all of its output before the next segment starts. Continue to write the ordinary carry digits through empty columns. Retaining any collection of whole segments and discarding the others thus produces only allowed digits.

For $T\subseteq S$, whenever both endpoints of an unordered pair in a segment belong to $T$, add both endpoints of *every* pair in that segment. Repeating this on the finite support gives the least closed superset. For closed $T$, the square of $y=\sum_{i\in T}d_i10^i$ retains precisely the complete segments touched, so $y,y^2$ are admissible. A proper nonempty $T$ gives $0<y<x$ and a smaller normalized solution. Minimality forces $y=10^q$ or $1071\cdot10^q$, proving Theorem 1.

## Rank of the weight equations

For pairs $(i,j),(u,v)$ in the same segment impose $f(i)+f(j)=f(u)+f(v)$. These equations use the actual positive carries into nonempty columns. If the space has dimension at least three, take $f,g$ independent modulo constants. The convex hull of $(f(i),g(i))$ is a polygon of dimension two, since a containing affine line would give dependence. The positions over one edge form a proper subset $T$ with two different endpoint labels. A linear functional exposing the edge has maximum $M$. A pair from $T$ has functional sum $2M$, hence so does every pair in its segment. Each endpoint then attains $M$, so $T$ is closed.

Theorem 1 forces the digits on $T$ to form $1071\cdot10^q$, with support $q,q+1,q+3$. In $1071^2$ raw columns 1,2,3 are $14,49,2$, with actual totals $14,50,7$. Carries 1 and 5 connect them. Additional nonnegative raw contributions in $x^2$ cannot reduce a carry, so the three translated columns still belong to one segment. Consequently
$$
 f(q)+f(q+1)=2f(q+1)=f(q)+f(q+3).
$$
All three $f$-weights coincide, as do the $g$-weights, contrary to the different endpoint labels. Thus at least $s-2$ independent equations hold if $|S|=s$.

For an arbitrary admissible $x$ with nonconstant weights, the integer coefficient matrix admits a nonconstant integer weighting $f$. Subtract its minimum and put
$$
 P(z)=\sum_{i\in S}d_i10^i z^{f(i)}.
$$
Each coefficient retains some of the original input digits. Each coefficient of $P^2$, grouped by weight sum, consists of entire carry segments and is admissible. For large $m$, $P(10^m)$ and its square concatenate their respective coefficients without overlap. Their fixed nonzero lowest input block has a fixed number of trailing zeros. After removing these, the resulting admissible integers tend to infinity.

## Where movement along a nonconstant direction must fail

For a least counterexample, positions of minimum and maximum integer weight form proper closed sets: two extremal weights sum to a value attained only by two weights at that extremum. Thus each end coefficient of $P$, after normalization, is 1 or 1071. At least five distinct weights occur. Two end coefficients have normalized units 1, making an isolated cross term end in 2 after normalization. Three and four terms have also been excluded. [Three-block proof](./A136863-three-block-obstruction.md) · [Four-block proof](./A136863-polynomial-blocks.md)

Give each nonzero output digit at $r$ the weight $g(r)$ shared by the pair sums in the segment generating it. Shift $f$ so $f(0)=0$ and adjust $g$ accordingly. Every nonconstant integer weighting of a least counterexample satisfies at least one of the following:

- Consecutive nonzero input positions $i<j$ satisfy $|f(j)-f(i)|\ge j-i$.
- Consecutive nonzero output positions $r<s$ satisfy $|g(s)-g(r)|\ge s-r$.

Otherwise both lists $i+\epsilon f(i)$ and $r+\epsilon g(r)$ remain strictly increasing for either $\epsilon=\pm1$. Both start at zero because the units come from $(0,0)$. Substitution $z=10^\epsilon$ into $P,P^2$ proves that the resulting digit lists still represent a number and its square. Negative powers after the weight shift cause no problem: the final digit positions are nonnegative and distinct. Choose the sign moving the highest input position of nonzero weight downward. Higher digits stay fixed and the normalized number decreases. At least five input digits remain, excluding both known solutions. This contradicts minimality.

## A failing family that passes both end tests and the closure test

For $e\ge10$, let
$$
 X_e=10^{12e}+\sum_{i=2e+1}^{10e}10^i+7\cdot10^{2e}
       +47017\cdot10^e+1071 .
$$
Its input digits are admissible. Its unique run of $2e-1$ zeros follows the leading digit. Prefixes of lengths 2 through $2e$ end in zero, while the number ends in 1; longer prefixes contain this uniquely placed run. Hence there is no common proper prefix and suffix of length at least two.

Since $1071^2=1147041,\ 2142\cdot47017=100710414<10^e$, the lowest $2e$ square digits are admissible. The first bad digit is precisely at $2e$, where
$$
 (47017^2+2\cdot1071\cdot7)\bmod10=3.
$$
Arbitrarily many leading digits also pass. With $U=X_e-10^{12e}<2\cdot10^{10e}$, the inequality $2\cdot10^{12e}U+U^2<10^{22e+1}$ gives $\lfloor X_e^2/10^{22e+1}\rfloor=10^{2e-1}$.

The support is $L\cup J\cup I\cup\{12e\}$, where $L=\{0,1,3\}$, $J=e+\{0,1,3,4\}$, $I=[2e,10e]\cap\mathbb Z$. A closed set containing an interior point $i$ of $I$ acquires both neighbors by $i+i=(i-1)+(i+1)$, hence eventually all of $I$. Either endpoint suffices too, by $2e+2e=0+4e$ and $10e+10e=12e+8e$. A single $j\in J$ brings in $2j\in I$ via $j+j=0+2j$. Once $I$ is present, $2e+2e=\ell+(4e-\ell)$ adds every $\ell\in L\cup J$, and $8e+8e=12e+4e$ adds the top. A set containing $\ell\in L$ and $12e$ contains an interior point by $\ell+12e=6e+(6e+\ell)$. Thus a proper nonempty closed set is either the top 1 or contained in the low 1071. If it contains the 7, the actual carry chain adds all three low positions. If it contains both ones, their pair is also in that chain. This verifies every closure condition in Theorem 1.

In fact every weighting is constant. The equalities $2f(i)=f(i-1)+f(i+1)$ make the weights on $I$ an arithmetic progression. Column $12e$ receives $8e+1$ ordered pairs from $I$ and sends positive carry into $12e+1$. The pairs $(6e,6e)$ and $(6e,6e+1)$ in those columns force the common difference to vanish. The equalities at $4e,16e$ then make all other weights equal to the same constant.

Thus a number with no repeated ends, full closure from every seed incompatible with the known solutions, only constant weights, and at least $2e$ admissible square digits at each end can still fail at the new quadratic column $2e$. A general proof requires more information on the coefficients and allowed outputs within connected columns. This family gives no counterexample to the conjecture.
