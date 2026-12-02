# The square junction above a low block of 1071

Suppose $x>1071$ ends in 1071, and both $x,x^2$ use $D=\{0,1,4,7\}$. Let $e$ be the next nonzero input position above the four low digits. Put $B=10^e$ and write
$$
 x=1071+Bw,\qquad w=tB+u,\qquad 0\le u<B .
$$

**Theorem.** The integer $t$ has at least three nonzero digits. Thus the input still needs three nonzero digits at or above the square junction $2e$, with no bound on $e$, the length of $t$, or the number of earlier nonzero digits. If $e\ge9$ and $t$ ends in 0 or 7, then the top nine digits of $u$, padded to width $e$, must contain 1 or 4.

## Three simultaneous digit constraints

Low multiplication gives $e\ge7,\ d_e=7,\ d_{e+1}\in\{1,4\}$. In particular $u>0$ ends in 17 or 47. [First-collision proof](./A136863-Sidon.md)

Put $z=u/B,\ y=w/B=t+z,\ k=\lfloor2142y\rfloor$. Since $1071^2<B$, the block decomposition is exact:
$$
 x^2=1071^2+B(2142w\bmod B)+B^2(w^2+k).
$$
Thus $z,\{2142y\},y^2+k/B^2$ all have admissible terminating expansions, padded with zeros. The last is $w^2+k$ scaled by $10^{-2e}$. As $w$ ends in 7, its square ends in 9, forcing $k\bmod10\in\{1,2,5,8\}$.

## A junction test uniform in $t$

Read the $e$ digits of $u$ upwards, multiplying by 2142. From carry $c$, input $d\in D$ is allowed if $(2142d+c)\bmod10\in D$, with next carry $\lfloor(2142d+c)/10\rfloor$. Starting at zero there are 136 reachable carries. The final one is $c=\lfloor2142u/B\rfloor$, and $(2142t+c)\bmod10\in\{1,2,5,8\}$.

Work backwards from the allowed final carries using only inputs 0 and 7. If $t$ ends in zero, the numbers of possible carries after 0 through 9 reverse steps are $58,38,27,18,21,17,15,8,3,0$. For $t$ ending in 7 they are $47,26,19,18,15,10,8,3,0,0$. Hence the top nine digits cannot all lie in $\{0,7\}$. The initial reachable set covers every possible carry from the unspecified lower digits.

## Excluding $t=10^h$ for large $h$

For $h\ge10$, set $J=(y^2+k/B^2)/10^h-10^h$. Shifting the decimal point and subtracting an integer leave the corresponding fractional digits admissible. Here
$$
 J=2z+\eta,\qquad 0\le\eta=(z^2+k/B^2)/10^h<10^{-h}+2143/B^2.
$$
For $L=\min(e,9)$, $10^L\eta<4/9$. Let $P_j$ be the first $j$ digits of $z$ interpreted as an integer. Since $0\le10^jz-P_j\le7/9$, for $1\le j\le L$,
$$
 \lfloor10^jJ\rfloor=2P_j+\kappa_j,\qquad \kappa_j\in\{0,1\}.
$$
A last digit 1 or 4 of $P_j$ would produce 2, 3, 8 or 9. Thus the top $L$ digits of $u$ all belong to $\{0,7\}$. For $e\ge9$ the reverse-carry test excludes this since $t$ ends in zero. For $e=7,8$ it contradicts the tens digit of $u$.

## Certificates at fixed $t$ and unbounded length

Read a prefix $P$ of $z$ from the top, of depth $d$, and set $S=10^d,\ Q=tS+P$. For a candidate with $e\ge d$, $Q\le Sy\le Q+7/9$. Test the following intervals for admissible integers.

1. The truncation $\lfloor S(y^2+k/B^2)\rfloor$ lies between $\lfloor Q^2/S\rfloor$ and $\lfloor((9Q+7)^2+81\cdot2142(t+1))/(81S)\rfloor$, since $B\ge S,\ k<2142(t+1)$.
2. Set $V=2142Q$. For each $k$ from $\lfloor V/S\rfloor$ to $\lfloor(V+1666)/S\rfloor$ with residue in $\{1,2,5,8\}$, test $[V-kS,V+1666-kS]\cap[0,S-1]$ for $\lfloor S\{2142y\}\rfloor$. Here $2142\cdot7/9=1666$.

Retain prefixes passing both tests. At every retained node with $d\ge7$, also test the complete endpoint $e=d$ directly. Each interval test finds the least admissible integer above or equal to the left endpoint and compares it to the right endpoint.

For $t=1$ the all-zero prefix needs a separate argument. If the top four digits of $z$ vanish, the second highest nonzero digit of $x$ is the leading digit of $u$. Since $x$ begins with 1 this must be 7. [Leading-digit proof](./A136863-leading.md) Now $2142z<1$; multiplying a significand beginning with 7 by 2142 yields a value in $[14994,16660)$, whose integer part cannot be admissible. This contradicts admissibility of $\{2142y\}=2142z$, so prune the all-zero prefix at depth four.

For $t=0,1,4,7$ the trees become empty at depths $10,4,8,2$; all admissible two-digit values of $t$ terminate by depth 9. For $t=10^h,\ h=2,\ldots,9$, the respective exhaustion depths are $14,13,12,9,9,9,9,9$. No complete node gives a solution. For $t=4\cdot10^h,\ h\ge1$, $x$ begins with 40 and its square with 16. For $t=7\cdot10^h$, $x$ begins with 7, already excluded. This exhausts $t$ with at most one nonzero digit.

## Two nonzero digits of $t$

A leading 7 is impossible. A leading 4 requires a following 1, since prefixes 40, 44 and 47 give square prefixes 16, 19 or 20, and 22, respectively. Thus $t=41\cdot10^h$. The tree covers $h=0$; $h\ge1$ makes $x$ start with 410, whose square starts with 16.

For leading 1, the second nonzero digit is 7 at distance $j\ge2$. Write $t=(T+7)H,\ T=10^j,\ H=10^h,\ h\ge0$. For $h\ge j+1$,
$$
 0\le (y^2+k/B^2)/H^2-(T+7)^2
 =2(T+7)z/H+z^2/H^2+k/(B^2H^2)<1,
$$
using $H\ge10T,\ T\ge100,\ B\ge10^7$. The resulting admissible truncation $(T+7)^2$ ends in 49. Hence $0\le h\le j$. For $2\le j<16$ these are 133 fixed pairs $(j,h)$. Their trees retain 4,262 nonroot prefixes altogether; the deepest tree is empty by depth 16, with all possible finite endpoints tested directly.

For $j\ge16$, put $\delta=j-h$. Subtracting the integer $TH+14H$ from $(y^2+k/B^2)/(TH)$ gives
$$
 J=2z+49\cdot10^{-\delta}+\varepsilon,\quad
 \varepsilon=\frac{14z}{T}+\frac{z^2}{TH}+\frac{k}{THB^2}
 <\frac{15}{10^{16}}+\frac{2143}{B^2},
$$
using $k<2142((T+7)H+1)$. Again the fractional digits of $J$ must be admissible. If $\delta\ge12$, then $10^L(49\cdot10^{-\delta}+\varepsilon)<4/9$ for $L=\min(9,e)$. The argument for $2z$ excludes 1 and 4 from the top $L$ digits of $u$, contradicting its tens digit for $e=7,8$, or the reverse-carry table for $e\ge9$ since $t$ ends in 0 or 7.

For $0\le\delta\le11$, $h=j-\delta\ge5$, so $t$ ends in zero and $\lfloor2142z\rfloor\bmod10\in\{1,2,5,8\}$. Check $\{2142z\}$ via $[2142P,2142P+1666]$, and check $J$ via the interval
$$
 \left[\left\lfloor2P+49S/10^\delta\right\rfloor,\
 \left\lfloor2P+49S/10^\delta+14/9+
 S(15/10^{16}+2143/10^{2m})\right\rfloor\right].
$$
Here $S=10^d$; take $m=7$ for $e=7$, and $m=8$ for all $e\ge8$. Some integer in the interval must have admissible residue modulo $S$; the integer part is unrestricted. For $e=7$ only zeros can follow the seventh digit of $z$. For $e\ge8$ all four successors can always be allowed, including every finite decimal in the tree.

| $\delta$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Exhaustion depth, $e=7$ | 8 | 9 | 10 | 7 | 8 | 6 | 8 | 9 | 9 | 8 | 8 | 8 |
| Exhaustion depth, $e\ge8$ | 9 | 10 | 11 | 7 | 8 | 6 | 9 | 10 | 11 | 10 | 10 | 9 |

The certificate covers all $j\ge16$, finishing the two-digit case. Run **python a136863_junction.py --certificate** in this directory to reproduce the trees and reverse-carry table. General $t$ with three or more nonzero digits remain unresolved. [Integer verifier](./a136863_junction.py) · [OEIS problem](https://oeis.org/A136863)
