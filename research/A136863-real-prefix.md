# Approximating the A136863 parabola from the leading digits

Write $D=\{0,1,4,7\}$. We study the compatibility of leading decimal digits of a real $x$ and its square.

## Admissible prefixes longer than any fixed multiple of the first gap

**Theorem.** For each integer $a\ge5$ there is an admissible terminating decimal $x$ with integer part 1 and first nonzero fractional digit 7 at position $a$, whose square has its first $a\lfloor a/5\rfloor$ fractional digits in $D$. For $a\ge9$, at least $2^{\lfloor a/9\rfloor-1}$ distinct admissible input prefixes with that same first nonzero digit give admissible first $a\lfloor a/9\rfloor$ square digits.

For any nonnegative integer $C$, choose $c$ using only $0,1,4$ so that $C+2c$ uses only $D$. Process digits from low to high. If $b$ is the current digit of $C$ plus the incoming carry, reduced modulo 10, the choices for $b=0,\ldots,9$ are respectively $0,0,1,4,0,1,4,0,1,1$. The total never exceeds $9+1+2\cdot4=18$, so the carry is 0 or 1 and a final carry is admissible. For an $L$-digit positive $C$, $c<4\cdot10^L/9<5C$. For $C=0$ take $c=0$.

Start with $c_0=1,c_1=7$. At each $j\ge2$ repair

$$
 C_j=\sum_{i=1}^{j-1}c_i c_{j-i},\qquad q_j=C_j+2c_j .
$$

The construction makes $c_j,q_j$ admissible. For example $C_2=49$ permits $c_2=11$, giving $q_2=71$. The first two square coefficients are $q_0=1,q_1=14$.

If $c_j\le K C_j$ at every step, then

$$
 c_j\le M_j=7^jK^{j-1}\operatorname{Cat}_{j-1}\le7(28K)^{j-1}.
$$

Indeed $M_1=7,\ M_j=K\sum_{i=1}^{j-1}M_iM_{j-i}$, and the Catalan number $\operatorname{Cat}_{j-1}\le4^{j-1}$. The bound on the convolution also gives $q_j\le(2+1/K)M_j<(28K)^j$ for $j\ge2$ with the values of $K$ used below, while $q_1=14<28K$. Write $P_r(t)=\sum_{j=0}^rc_jt^j$. The coefficient at degree $j$ in $P_r^2$ is at most $q_j$ by nonnegativity, with equality through degree $r$.

Take $K=5,r=\lfloor a/5\rfloor$. Since $140^{2r}<10^{5r}\le10^a$, all coefficients of $P_r,P_r^2$ fit into disjoint blocks of $a$ digits. Hence $x=P_r(10^{-a})$ is admissible and the first $r$ fractional blocks of its square are the admissible $q_1,\ldots,q_r$. The coefficient $c_1=7$ gives the required first nonzero input position.

For two choices at every subsequent degree, suppose $C=C_j>0$ has $L$ digits. If the basic repair $c>0$, choose $c$ or $c+7\cdot10^{L+1}$; the latter places a disjoint high block 14 above $C+2c$. If $c=0$, then $C$ is already admissible, so choose $7\cdot10^L$ or $7\cdot10^{L+1}$. Both choices are positive and smaller than $800C$. All $c_j$ are now positive, so $C_j>0$ persists. Use $K=800,r=\lfloor a/9\rfloor$ and $22400^{2r}<10^{9r}\le10^a$ for the same block argument, proving the stated count.

The exponential coefficient bound also gives a convergent power series near zero. With $a$ fixed, higher coefficients may exceed $a$ digits. The construction guarantees the specified finite prefix. It does not yield a new infinite admissible decimal on the real parabola; as $a$ tends to infinity these inputs approach $x=1$.

## Continuum many admissible points on the tangents at the two known points

Let $K_D=\{\sum_{j\ge1}d_j10^{-j}: d_j\in D\}$. At $(1,1)$ the tangent is $y=1+2(x-1)$. For any binary sequence $(\varepsilon_j)$, the number

$$
 x=1+7\sum_{j\ge m}\varepsilon_j10^{-2j}
$$

and its tangent ordinate use only $D$: each 7 doubles into a disjoint block 14. Increasing $m$ gives points arbitrarily close to tangency. Distinct sequences give distinct points, hence continuum many irrational ones as well.

At $(1071,1147041)$ the tangent has slope 2142 and $2142\cdot47017=100710414$ uses only admissible digits. After 1071, choose 47017 or zero independently in disjoint ten-digit fractional blocks. The ordinate has corresponding blocks 100710414 or zero. Dividing the two coordinates by $10^3,10^6$, respectively, gives continuum many admissible tangent points near $(1.071,1.147041)$.

## An interval of translations at slope 2

Put $E=D-2D,\ S=K_D-2K_D$. The set $E$ represents every residue modulo 10 and contains every integer from $-2$ through 2. We show $[-0.2,0.1]\subseteq S$.

For every $\eta\in[0,1]$ there exists $v\in\{-2,-1,0\}$ with $\eta+v\in S$. First truncate $0\le\eta<1$ to a finite decimal. Read its digits $d$ backwards from final carry $v_{\rm next}=0$. Choose $e\in E$ with $e+v_{\rm next}\equiv d\pmod{10}$, and set $v_{\rm prev}=(e+v_{\rm next}-d)/10$. Since $-14\le e\le7$, induction gives $v_{\rm prev}\in\{-2,-1,0\}$. Summing over positions represents the truncation plus its initial $v$ in $S$. Choose a subsequence with constant initial $v$, and apply compactness of $S$, which also includes the endpoint case $\eta=1$.

Every $t\in[-0.2,0.1]$ has the form $(d+\eta)/10$ with $d\in\{-2,-1,0\}$ and $0\le\eta\le1$. Choose $\eta+v\in S$ as above. Since $d-v\in[-2,2]\cap\mathbb Z\subseteq E$, the identity $10S=E+S$ gives $t\in S$. This controls a full interval of tangent translations, while the quadratic remainder in the parabola equation remains to be controlled.

## An upper dimension bound for the actual square intersection

Let $A$ consist of real $1\le x<10$ for which both $x,x^2$ have ordinary decimal expansions using only $D$, using trailing zeros for terminating decimals. Then

$$
 \overline{\dim}_{\rm B}(A)\le\frac{\log_{10}12}{2}<\log_{10}4 .
$$

The Hausdorff dimension obeys the same bound. Upper box dimension measures logarithmic growth of the number of covering intervals as their length tends to zero.

First observe a digit gap. For any two nonnegative admissible reals $Y,Y'$ and integer $j\ge0$, the distance from $10^j(Y'-Y)$ to $10\mathbb Z+\{2,5,8\}$ is at least $2/9$. The difference of the two integer truncations has residue modulo ten in $D-D$, excluding 2, 5 and 8. Their remaining fractional parts both lie in $[0,7/9]$, changing the difference by at most $7/9$.

If $x$ starts with 7 its square lies in $[49,61)$, with no admissible integer part. If $x$ starts with 4, the integer part of $x^2$ is between 16 and 22 and must be 17. Thus $4.14\le x<4.18$: prefixes 40, 410 and 411 give $x<\sqrt{17}$, while 44 and 47 give $x>\sqrt{18}$. If $x$ starts with 1, its first fractional digit must be 0 by the same interval estimates as for integers in [the leading-digit argument](./A136863-leading.md). A prefix $1.04\ldots$ gives a square in $[1.0816,1.10)$, with forbidden hundredths digit 8 or 9. For $1.075\le x\le1.07778$, the square lies in $[1.15,1.17)$, with forbidden hundredths digit 5 or 6. Thus the leading-1 cases lie in $[1,1.02]$ or $[1.07,1.075]$.

After a common prefix suppose two inputs differ by $\Delta>0$ in fractional digit $j$, followed by $b$ identical digits. Then

$$
 10^j(x'-x)\in[\Delta-e_b,\Delta+e_b],\qquad e_b=(7/9)10^{-b}.
$$

Since $x'^2-x^2=(x'+x)(x'-x)$, the input pair in each row cannot occur in two solutions of that row sharing their next digit. Take $b=1,\ e_1=7/90$; $j\ge1$ permits the scaling in the last row.

| Range of $x,x'$ | Compared digits at $j$ | Scale on the square difference | Forbidden interval after scaling |
|---|---|---|---|
| $[1,1.02]$ | 0, 1 | $10^j$ | $(2-2/9,2+2/9)$ |
| $[1.07,1.075]$ | 0, 7 | $10^j$ | $(15-2/9,15+2/9)$ |
| $[4.14,4.18]$ | 1, 7 | $10^{j-1}$ | $(5-2/9,5+2/9)$ |

For the second row $2.14(7-7/90)>15-2/9$ and $2.15(7+7/90)<15+2/9$. For the last, $0.828(6-7/90)>5-2/9$ and $0.836(6+7/90)<5+2/9$.

Fix a row and any prior prefix. For each choice of digit $j+1$, at most three choices for digit $j$ can extend to a solution in that row. Thus at most $3\cdot4=12$ two-digit extensions survive per prefix. Iterating gives the box bound $\log_{10}(12)/2$; an odd length costs only a constant factor in the covering count. Taking the finite union over the three ranges gives the result. The positive upper bound gives neither countability nor a classification.
