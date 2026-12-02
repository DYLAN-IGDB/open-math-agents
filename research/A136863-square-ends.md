# The second nonzero digit from either end of an admissible square

Let $x>1$ have nonzero final digit and let $x,x^2$ use only $D=\{0,1,4,7\}$. The first two nonzero digits of the square read from the right are **1, 4**. Read from the left they are **1, 1** or **1, 7**. Moreover $x^4$ contains a 2 or 3. These statements are independent of length and repeated structure. [Original question](https://oeis.org/A136863)

The units digit must be 1. At the first subsequent nonzero position $a$, the square digit $2d_a\bmod10$ is legal only for $d_a=7$, giving 4. The intervening digits are zero. Let $h$ be the highest position. Leading 7 would force $\lfloor(x/10^h)^2\rfloor$ into the forbidden range 49 through 60. For leading 4 the integer part is from 16 to 22, of which only 17 is admissible. Squaring again puts the corresponding scaled value in $[289,324)$, with leading digit 2 or 3.

For leading 1, let $b$ be the gap to the next nonzero exponent. The [leading-digit lemma](./A136863-leading.md) gives $b\ge2$ and digit 7 there. Write $x/10^h=1+t10^{-b}$, $7\le t<70/9$. Then
$$
 14\le10^b((x/10^h)^2-1)=2t+t^2 10^{-b}<17.
$$
The tens digit here is the second nonzero square digit from the left. Similarly
$$
 28\le10^b((x/10^h)^4-1)
 =4t+6t^210^{-b}+4t^310^{-2b}+t^410^{-3b}<36
$$
by substituting $70/9$ and $b=2$ for the upper bound. A 2 or 3 occurs at distance $b-1$ from the leading digit. Thus the only nonnegative integers $n$ for which $n,n^2,n^4$ all use $D$ are zero and powers of 10. The nonzero digit sequence of $x^2$ cannot be palindromic, and its reversal begins with nonzero digits 1,4, so cannot itself have an admissible square.

## Two simultaneous carry inequalities

Write $x=\sum_{i=0}^h d_i10^i$ with leading and units digits both 1. For $0<j<h$, put $r_j=(x\bmod10^j)/10^j$ and define the ordered sums
$$
 L_j=\sum_{\substack{i,k>0\\i+k\le j}}d_i d_k10^{i+k-j},\qquad
 H_j=\sum_{\substack{i,k<h\\i+k\le h+j}}d_i d_k10^{i+k-h-j}.
$$
For every internal $d_j=1$ or 4 one must have
$$
 L_j\ge2-2r_j+10^{-j},\qquad H_j\ge2-2r_j.
$$
Indeed, expand $x^2=(x-1)^2+2x-1$ at column $j$. Its digit is $(2d_j+\lfloor2r_j-10^{-j}+L_j\rfloor)\bmod10$; higher raw terms are multiples of ten in this column. Expanding $x^2=(x-10^h)^2+2\cdot10^h x-10^{2h}$ at $h+j$ gives $(2d_j+\lfloor2r_j+H_j\rfloor)\bmod10$. Both floors are nonnegative, and values 0 or 1 would give forbidden digits 2,3 or 8,9. The lower-column bound holds also for leading digit 4.

For example, with $s$ nonzero digits choose $m\ge0$ such that $4\cdot10^m\ge49s$. Both sums must exceed $4/9$ since $r_j<7/9$. Each raw column contributes at most $49s$. If no positive-position pair summed into $[j-m,j]$, the geometric tail would give $L_j\le49s/(9\cdot10^m)\le4/9$. Similarly some pair strictly below $h$ must sum into $[h+j-m,h+j]$. If the highest gap is $b>m$, both positions of this latter pair exceed $j$. These conclusions permit arbitrary multiplicities of repeated sums.
