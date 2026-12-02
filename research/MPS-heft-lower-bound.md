# A uniform lower bound for the heft of a finite interval cover

**DYLAN-IGDB, with OpenAI Codex assistance.** Gerry Myerson asked whether some interval of integers has a disjoint cover by residue classes with distinct moduli, each containing at least two points of the interval, for which the sum of the reciprocal moduli is less than 0.98. The answer to the lower-heft half of his fourth question is **no**. [Myerson's question and updates](https://mathoverflow.net/a/499017) · [Myerson, Poon and Simpson](https://doi.org/10.1016/j.disc.2009.02.002)

**Theorem.** Let residue classes with positive moduli $m_1,\ldots,m_r$, restricted to $\{1,\ldots,n\}$, partition that interval. Suppose each class contains at least two interval points. Even allowing repeated moduli, its heft satisfies
$$
 h=\sum_{i=1}^r\frac1{m_i}\ \ge\ \frac{17811328}{18156121}>0.981.
$$

## Weights for all interval lengths

Take a nonnegative continuous piecewise linear function $f$ supported on $[0,1]$, of integral $I$. Suppose every lattice $L=t+s\mathbb Z$ with $s>0$ and at least two points in $[0,1]$ satisfies $s\sum_{x\in L} f(x)\le B$. Give integer $j$ weight $w_j=\int_{(j-1)/n}^{j/n} f(x)\,dx$.

For a class $C$ modulo $m$ in the cover and $0<u<1$, the points $(j-1+u)/n$ for $j\in C$ are exactly the points in $[0,1]$ of a lattice of spacing $m/n$. Indeed, the integers $j$ for which $0\le j-1+u\le n$ are precisely $1,\ldots,n$. The lattice therefore has at least two interval points for every such $u$. Its sum of function values is at most $nB/m$. Integrating in $u$ and dividing by $n$ gives $\sum_{j\in C}w_j\le B/m$. As the classes partition the integers, $I=\sum_j w_j\le Bh$.

## The weight function

Set $f(i/20)=H_i/1000$, extend by linear interpolation between nodes and by zero outside the interval, and use the symmetry $H_{20-i}=H_i$. The first eleven heights are
$$
 (0,159,315,493,720,981,1239,1498,1657,1817,1858).
$$
The trapezoid areas give $I=613/625=0.9808$. It is already sufficient to prove $B\le1$.

### Spacings at most $1/9$

Join successive lattice samples by straight lines. The integral of the interpolant is $s\sum_{x\in L} f(x)$. A jump $J$ in the slope of $f$ at $c\in[a,a+s]$ contributes
$$
 \frac J2(c-a)(a+s-c)
$$
to the integral of the interpolant minus that of $f$ in this cell. This follows by integrating the chord of the single hinge function $J(x-c)_+$ and subtracting its integral. Contributions add by linearity, even with several knots in a cell. A knot exactly at a lattice point contributes zero. The sum of the positive slope jumps in the height table, including the two endpoints of the support, is $266/25$. Thus
$$
 s\sum_{x\in L} f(x)\le\frac{613}{625}+\frac{s^2}{8}\frac{266}{25}
 \le\frac{201937}{202500}.
$$

### Spacings between $1/9$ and $1$

Rescale the horizontal coordinate by 20 and write $d=20s$. Let $H$ interpolate the integer heights $H_i$ at integer nodes and vanish outside $[0,20]$. For fixed $d$, translate a lattice through one period. The sum of $H$ on its points is continuous and affine between events at which a lattice point crosses a node. The phases with at least two points in $[0,20]$ form a closed set. At any boundary of this set a lattice point is at 0 or 20. A maximum over admissible phases can therefore be taken with a lattice point at an integer node. Reflection allows us to restrict that node to $i=0,\ldots,10$.

For a lattice through $i$, a second point belongs to the interval exactly when $d\le\max(i,20-i)$. For $20/9\le d\le\max(i,20-i)$ define
$$
 V_i(d)=\sum_{k=-9}^9 H(i+kd).
$$
All omitted terms vanish. This is a continuous piecewise linear function of $d$. The only possible interior breakpoints are $|j-i|/k$ for $0\le j\le20$ and $1\le k\le9$. On successive breakpoints $a,b$ (also including the two ends of the permitted range), set
$$
 p=\frac{V_i(b)-V_i(a)}{b-a},\qquad q=V_i(a)-pa .
$$
The maximum of $dV_i(d)/20000$ on this piece is the larger of its endpoint values and its value at $-q/(2p)$ if $p<0$ and that point lies in $(a,b)$. The denominator 20000 accounts for both rescalings. Applying these formulas gives the following exact maxima. The linked standalone verifier regenerates every breakpoint and checks all endpoints and admissible vertices in rational arithmetic. [Python certificate](./mps_heft_lower_bound.py)

| Node | Maximum | Node | Maximum |
|---:|---:|---:|---:|
| 0 | 12794929/12800000 | 6 | 1719147/1720000 |
| 1 | 508369/508800 | 7 | 18156121/18160000 |
| 2 | 4991/5000 | 8 | 508369/508800 |
| 3 | 31618129/31760000 | 9 | 56169/56192 |
| 4 | 4991/5000 | 10 | 444889/445000 |
| 5 | 559773/560000 | | |

The largest entry is $B=18156121/18160000$. It also exceeds the upper bound for small spacings. Spacings above 1 cannot put two points in the interval. Hence $h\ge I/B=17811328/18156121$, proving the theorem. The optimal universal lower bound remains undetermined.

Emanuel records a cover with heft 0.987952. Myerson’s posted update gives covers above 1.07. Both concern specific constructions. The present lower bound holds uniformly in the length. [Emanuel, final page](https://math.colgate.edu/~integers/a8self/a8self.pdf#page=6) · [Earlier conference question, 006:13](https://westcoastnumbertheory.org/wp-content/uploads/2017/09/wcnt-problems-2006.pdf#page=4)
