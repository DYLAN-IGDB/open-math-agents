# Long residue classes in a three-hit interval cover

Consider a partition of $[1,n]\cap\mathbb Z$ by complete residue classes restricted to the interval, of distinct moduli greater than 1, each containing at least three points. A triple has exactly three points; a long class has at least four. **Theorem.** For any fixed prime $p$, the moduli of the long classes cannot all be powers of $p$. In particular there must be a long class, and the long moduli collectively have at least two different prime divisors. This applies to every length and does not require modulus 4. [Original conference question](https://westcoastnumbertheory.org/wp-content/uploads/2017/09/wcnt-problems-2006.pdf#page=4) · [Myerson's restatement](https://mathoverflow.net/a/499017)

## A quadratic moment on three equal layers

Set $h=\lceil n/3\rceil$. Pad $n=3h-1$ with one dummy point on the right, and $n=3h-2$ with one at each end. Split the padded interval into thirds with local coordinate $j=0,\ldots,h-1$. For any complete triple $a,b=a+d,c=a+2d$, completeness gives $a-d\le0$ and $a+3d\ge n+1$. Therefore
$$
 a\le\lfloor n/3\rfloor,\quad \lceil n/3\rceil+1\le b\le\lfloor2n/3\rfloor,\quad c\ge\lceil2n/3\rceil+1.
$$
For example $a\le d$ gives $3a\le c\le n$, while $b+2d\ge n+1$ and $d\le b-1$ give $3b\ge n+3$; reflect for the other bounds. Thus the triple has one point per layer, at local coordinates $u,u+d-h,u+2(d-h)$.

Set $g(j)=j(h-1-j)$, $G=\lfloor(h-1)^2/4\rfloor$. Give the layers respective weights $g,-2g,g$. Dummy endpoints have weight zero, so the total physical weight vanishes. Each triple contributes $-2(d-h)^2$. For a complete class let $S_i$ be its sum of $g$ on layer $i$. The sets $g(j)\ge y$ for $1\le y\le G$ are intervals of identical length across layers. Their counts in the class differ by at most one, and dummy points contribute nothing. Summing over $y$ yields $|S_i-S_j|\le G$. A long class therefore contributes at most $2G$.

If there are $t$ triples and $s$ long classes then
$$
 \sum_{\rm triples}(d-h)^2\le sG,\qquad t(t^2-1)\le12sG.
$$
Indeed centering at the mean only reduces the sum of squares, and sorted distinct steps have pairwise differences at least $j-i$. Their variance sum is at least $\sum_{i<j}(j-i)^2/t=t(t^2-1)/12$ for $t>0$.

## Reduction and large lengths

Take a shortest counterexample for this fixed $p$. If a row has modulus $\ell=2$ or 3, every other modulus must be divisible by $\ell$: otherwise its first $\ell$ hits would meet that row. Restrict to a different residue modulo $\ell$ and rescale. It is nonempty since $n\ge2\ell+1$, and every retained class keeps all its hits, with distinct reduced modulus exceeding 1. If $\ell=p$ the long moduli remain powers of $p$; if $\ell\ne p$ there were no long classes. This contradicts minimality. Hence all moduli are at least 4. Lengths $n\le3$ are impossible.

A triple has $n/4<d\le(n-1)/2$ since residue counts are floors or ceilings of $n/d$. Hence $t\le(n+1)/4$ and long classes cover at least $(n-3)/4$ points. If $s=0$ this already fails. For $p\ge7,s=1$, at least four hits require $n\ge22$ and the single class covers at most $(n+6)/7<(n-3)/4$. For $p\ge7,s\ge2$, the largest modulus is at least $7^s$, so $n\ge3\cdot7^s+1\ge24s$. All long classes cover at most $n/6+s\le5n/24<(n-3)/4$.

For $p=2,3,5$, the available long steps begin at 4, 9, 5 respectively, with reciprocal sum at most $1/2$; $s\le\log_2 n$. Thus $3t\ge n/2-s$. When $n\ge4096$, $\log_2 n\le n/256$ by monotonicity of $n/\log_2n$, giving $t\ge n/8$ and $t\ge2$. Now
$$
 t(t^2-1)\ge3t^3/4\ge3n^3/2048,\qquad 12sG<sn^2/3\le n^3/768,
$$
contradicting the moment bound.

## Finite certificate and periodic constructions

For $3\le n\le4095$, enumerate $d=p^j\ge4$ with $3d<n$ and complete residues hitting at least four points. Sum the largest available counts per modulus to get an upper bound $C$ on long hits. Independently sum the largest available weights per modulus (including the option 0) to get $W$. Put $t_0=\max(0,\lceil(n-C)/3\rceil)$. The test $t_0(t_0^2-1)>6W$ excludes all lengths except $3,13,25,26$ for $p=2$, and 3 for $p=3,5$. For these lengths enumerate all disjoint long-class selections and all triples in the uncovered points with unused moduli. No selection leaves a multiple of three points, covers each with some candidate triple, and has at least one available distinct modulus per three remaining points simultaneously. This finishes the theorem without any external search bound. [Standalone certificate](./mps_three_layers.py)

More generally fix a periodic family of globally disjoint long classes with moduli dividing $P$, and try to complete it by distinct triples. For $n=3h$ with $P\mid h$ the holes have identical coordinates in each layer, so their total weight is zero and every completing triple has $d=h$. At most one is allowed. One hole per layer forces $h=P$ with one hole per period, whose residue modulo $P$ would complete a distinct finite exact cover of all integers. Zero holes already give such a cover. Both are impossible: evaluate the partition generating function for a common period at a primitive root of order the largest modulus. Only the largest-modulus term is nonzero while the full interval sum is zero.

Even for $P\nmid h$ a fixed family permits only finitely many lengths. Write $h=qP+v$ and fix $v$ and the padding convention. Let $H$ be the periodic hole indicator, nonempty by the root-of-unity argument. Equality of the three hole counts depends only on $v$; their common value, if equal, is $t=q\sum H+\text{constant}$, with the sum over a period. In a triple the local coordinates satisfy $u+w=2v'$, so the hole-coordinate sums must too. The squared-coordinate difference $D_2=\sum u^2+\sum w^2-2\sum(v')^2$ must satisfy $6D_2\ge t(t^2-1)$. Summing by periods makes the first-moment difference at most linear in $q$ and $D_2$ at most quadratic (equal densities cancel the cubic term). Thus $t(t^2-1)-6D_2$ is eventually positive, excluding all sufficiently large lengths in each residue class.

The same program checks every family with $1\le P\le30$, steps at least 4 dividing $P$, and all $n\ge106$. None passes the count and two moment tests. It bounds the infinite $q$ tail when the cubic and its first difference are positive and its second difference nonnegative. There are 11,911 families for $P=24$ and 20,777 for $P=30$. With Emanuel's general exclusion for $n\le105$, the lcm of the long moduli in a shortest example must exceed 30: if it were smaller, those rows would be globally disjoint since the interval contains a common period. General existence remains open. [Emanuel's thesis, chapter 4](https://doi.org/10.25949/19441907)
