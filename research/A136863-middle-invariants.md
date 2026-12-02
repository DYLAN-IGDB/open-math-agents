# Middle carries and weighted digit sums in A136863

Let $D=\{0,1,4,7\}$. The first result tests a local window in a square. The second identifies information lost by a finite collection of global weighted sums.

## A window of raw convolution columns

Write the digits of an $n$-digit integer $x$ as $d_i$, starting at index zero, and put $C_j=\sum_{i+k=j}d_i d_k$. Let $c_j$ be the carry entering column $j$, with $c_0=0$. As $C_j\le49n$, induction gives $0\le c_j\le49n/9$. Both bounds also hold with the number of nonzero digits in place of $n$.

Take $j\ge\ell$ with $10^\ell>49n/9$. Compute a provisional digit for column $j$ by setting the incoming carry at $j-\ell$ to zero:

$$
 R=\sum_{r=0}^{\ell} C_{j-\ell+r}10^r,\qquad
 u=\lfloor R/10^\ell\rfloor\bmod10.
$$

The true digit is $\lfloor(R+c_{j-\ell})/10^\ell\rfloor\bmod10$, hence either $u$ or $(u+1)\bmod10$. **If $u\in\{2,5,8\}$, every possible incoming carry gives a forbidden digit.** This uses the forbidden pairs $2,3$, $5,6$ and $8,9$. The window length grows only logarithmically in $n$.

For a stronger test let $P=10^{\ell+1}$ and mark residues whose padded $\ell+1$ digits belong to $D$. If the forward distance modulo $P$ from $R\bmod P$ to the next marked residue exceeds $\lfloor49n/9\rfloor$, no allowed incoming carry can make the whole window admissible. This does not establish that every putative new solution has a rejecting window.

## False outputs matching fixed moduli and quadratic moments in each residue class

Take $a\ge3$, $T=10^a$ and $X=T^5+7T+1$. Its digits are admissible. It is not a palindrome: its single 7 at $a$ would reflect to $4a$. It has no nonempty suffix of the form $WW$, even with leading zero padding. If the block width were $p$, the units digit 1 would force a 1 at $p$, hence $p=5a$. The low block contains the unique 7 and cannot repeat.

Compare the true square and an auxiliary integer:

$$
\begin{aligned}
 X^2&=T^{10}+14T^6+2T^5+49T^2+14T+1,\\
 Y&=T^{10}+11T^6+7T^5+44T^2+17T+1.
\end{aligned}
$$

The coefficients occupy disjoint decimal positions. The only forbidden digits of $X^2$ are 9 and 2 at positions $2a,5a$. All digits of $Y$ belong to $D$. The four digit changes at $a,2a,5a,6a$ are $3,-5,5,-3$, giving

$$
 Y-X^2=3T-5T^2+5T^5-3T^6=-T(T-1)^3(3T^2+4T+3).
$$

For every period $m\mid a$ all changed positions are zero modulo $m$. The changes to the zeroth, first and second moments of the digits are

$$
 3-5+5-3=0,\qquad a(3-10+25-18)=0,\qquad
 a^2(3-20+125-108)=0.
$$

The moments therefore agree in every residue class modulo $m$, even with a different quadratic weight polynomial in each class.

One may prescribe finitely many integer moduli, periods and lengths of windows at either end. Write the least common multiple of the moduli as $2^i5^jq$, with $\gcd(q,10)=1$. Choose $a$ sufficiently large, divisible by all periods and by the order of 10 modulo $q$ when $q>1$. The factors $T$ and $(T-1)^3$ then give $Y\equiv X^2$ modulo every prescribed modulus. The bottom $a$ and top $4a$ digits also agree.

In column $j$ the exact relation is $C_j+c_j-e_j-10c_{j+1}=0$, where $e_j$ is the true square digit. Multiply by any weight above and sum over all columns. The equality survives replacing the $e_j$ by the digits of $Y$, even with the actual bounded carries unchanged. Thus these global checks, the moduli, the end windows and admissibility of every output digit do not certify the true square. The local test does reject this family: column $5a$ has raw coefficient 2, with no raw contributions strictly between $2a$ and $5a$. For large $a$, the logarithmic window yields provisional digit 2. Other types of middle invariants remain possible.

## Verification of the whole-word argument

In [the word-power proof](./A136863-word-powers.md), the high truncation is $\lfloor x^2/10^{2n-p}\rfloor$. The bound $(161B-112)/(81B)<2$ leaves only $H,H+1$. The bottom two blocks follow independently from a congruence modulo $B^2$. Both identities hold even if their positions overlap. When stripping trailing zeros, keep $B=10^p$: remove the zeros from the word, pad it on the left to width $p$, and repeat it the original number of times. This gives precisely the original integer after stripping its trailing zeros. The all-zero word gives 0.
