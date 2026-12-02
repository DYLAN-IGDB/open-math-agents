# Necessary conditions on five arbitrary blocks

Let a polynomial $P$ have exactly five nonzero coefficients, all positive integers. An integer is admissible if all its decimal digits lie in $D=\{0,1,4,7\}$. Suppose all coefficients of $P,P^2$ are admissible. No block contents, lengths, exponents or trailing zeros are fixed.

1. The five exponents $s_0,\ldots,s_4$ form an arithmetic progression. After stripping trailing zeros, the coefficients $A,B,C,D_1,E$ have last three digits **771, 417, 771, 417, 771**, respectively.
2. Their numbers of trailing zeros are $v_0,v_0+d,v_0+2d,v_0+3d+H,v_0+4d+2H$, with $H\ge3$.
3. Both $A^2,E^2$ are admissible. Since $A,E$ end in 771, each is a normalized solution distinct from 1 and 1071. Thus either endpoint would itself be a counterexample. This excludes every symmetric or asymmetric five-term construction with a known normalized solution at either endpoint.

Five blocks with two already unknown endpoints remain open. See also the earlier [fixed-prefix construction](./A136863-polynomial-lift.md) with endpoint terms $1071+47017z$.

## Twenty candidate exponent supports

Remove the lowest monomial factor so $s_0=0<s_1<\cdots<s_4$. Every vector satisfying $f_i+f_j=f_k+f_l$ whenever $s_i+s_j=s_k+s_l$ has the form $f_i=\alpha+\beta s_i$. Otherwise the convex hull of $(s_i,f_i)$ is two-dimensional. The points on any edge form a proper subset of two to four support points. A linear functional exposing the edge shows that any exponent sum formed within that subset has *all* its representations within the subset. Its subpolynomial thus inherits admissibility of all square coefficients, which has already been ruled out for two, three and four terms. [Two and four blocks](./A136863-polynomial-blocks.md) · [Three blocks](./A136863-three-block-obstruction.md)

With $s_0=0$, the equal-sum equations in four variables must have row rank three. Every nontrivial equality has the form $s_a+s_b=s_c+s_d,\ a<c\le d<b$. Enumerate these rows on the five indices. For each triple of rows use signed three-by-three minors to compute its kernel direction. Retain strictly increasing positive coordinates and divide out their common factor. Exactly 20 candidate supports result. Their realizability has not been assumed.

## Lowest nonzero column in each coefficient

Write $v_i$ for the trailing-zero counts and $d_i$ for the stripped units digits. Endpoint squares force $d_0=d_4=1$, and the unique products with their neighbors give $d_1=d_3=7$; $d_2$ can be 1, 4 or 7. The squares of coefficients 1 and 3 at exponents $2s_1,2s_3$ have last nonzero digit 9 and require companion terms. By ordering, these can only come from $\{0,2s_1\}$ and $\{2s_3-s_4,s_4\}$, respectively.

For each remaining support and each $r$, take all unordered pairs $i\le j$ with $s_i+s_j=r$. Let $G_r$ be the nonempty subset attaining the least $v_i+v_j$. Then
$$
 \sum_{(i,j)\in G_r}(2-[i=j])d_i d_j\bmod10\in D .
$$
Residue zero is allowed, since it can carry upwards. Enumerate the choices of $G_r$, imposing equality of weights inside the group and strictly greater weight outside. Adding an affine function of $s_i$ to $v_i$ preserves the groups, allowing the normalization $v_0=v_4=0$ with three real variables. The constraints are homogeneous. Any feasible solution can be scaled until each strict difference is at least 1, after which integer Fourier–Motzkin elimination tests feasibility exactly.

Only $s=(0,1,2,3,4)$ and $d_2=1$ survive. The columns admitting multiple representations have these lowest pairs:

| $r$ | Lowest pairs |
|---:|---|
| 2 | $(0,2),(1,1)$ |
| 3 | $(1,2)$ |
| 4 | $(2,2)$ |
| 5 | $(2,3)$ |
| 6 | $(2,4),(3,3)$ |

Rows 2 and 6 give $2v_1=v_0+v_2,\ 2v_3=v_2+v_4$; row 3 gives $v_1+v_2<v_0+v_3$. Thus the two consecutive progressions have common differences differing by a positive integer $H$.

## The middle carries and the last three digits

Factor out the common affine part of the trailing-zero exponents and remove the known lowest powers of ten from individual square coefficients. For $T=10^H$ all nine integers
$$
 A^2,\quad 2AB,\quad B^2+2AC,\quad 2BC+2TAD_1,\quad
 C^2+2TBD_1+2T^2AE,\quad 2CD_1+2TEB,\quad
 D_1^2+2CE,\quad 2D_1E,\quad E^2
$$
must be admissible. Starting from units $(1,7,1,7,1)$, append allowed tens and then hundreds to each coefficient, retaining candidates whose nine output digits at that position are all allowed. Integer multiplication includes every carry. For $H\ge3$, $T\bmod1000=0$, so a single computation suffices.

| $H$ | Unique last-two-digit vector | Last-three-digit vectors |
|---:|---|---|
| 1 | $(71,47,11,47,71)$ | None |
| 2 | $(71,17,71,17,71)$ | None |
| $\ge3$ | $(71,17,71,17,71)$ | Only $(771,417,771,417,771)$ |

This proves the three assertions. Run **python a136863_five_blocks.py** to reproduce the 20 supports, the unique trailing-zero pattern and the last-three-digit certificate. [Exact verifier](./a136863_five_blocks.py) · [OEIS problem](https://oeis.org/A136863)
