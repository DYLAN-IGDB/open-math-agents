# An effective bound for repeating a whole word in A136863

Let $D=\{0,1,4,7\}$. Take a decimal word of length $\ell$ over $D$ with nonzero value $w$, allowing leading zeros. Put $B=10^\ell$. Writing the word $t$ times produces

$$
 x_t=w(1+B+\cdots+B^{t-1})=c(B^t-1),\qquad
 c=w/(B-1)=A/q
$$

in lowest terms. Since the word contains no 9, $0<c<1$.

**Theorem.** Set $m=q/\gcd(q,(B-1)/q)$. Whenever $t\ge m$, the square $x_t^2$ contains a forbidden digit. Thus for each fixed word it suffices to check $1\le t<m$. This bound works for arbitrary word lengths, but neither the length nor $m$ has a uniform upper bound.

**Proof.** Write $B=1+qv$. The binomial theorem gives $B^j\equiv1+jqv\pmod{q^2}$, so $m$ is the least positive integer for which $q^2\mid B^m-1$. Let

$$
 R=B^m,\qquad J=c^2(R-1).
$$

Then $J$ is an integer, $1\le J<R-1$.

First let $t>m$. Since $R$ is a power of ten coprime to $q$, the equality $q^2x_t^2=A^2(B^t-1)^2$ gives $x_t^2\equiv-J\pmod R$. Its bottom $m\ell$ digits therefore represent $R-J$. At the high end,

$$
 Rx_t^2/B^{2t}=J+c^2(1-2R/B^t+R/B^{2t}).
$$

The parenthesis lies strictly between zero and one because $B^t\ge10R$. Thus $\lfloor Rx_t^2/B^{2t}\rfloor=J$, a truncation of the same square. If the square were admissible, $J$ and $R-J$ would be positive admissible integers summing to a power of ten. At the lowest position occupied by either, no carry enters, and their digits must sum to 10. No pair of nonzero digits in $D$ can do so.

Finally, if $t=m$, then $x_m^2=J(R-1)=(J-1)R+(R-J)$. When padded to $m\ell$ digits, the two blocks have corresponding digits summing to 9. The sets $D$ and $9-D=\{9,8,5,2\}$ are disjoint. This again forces a forbidden digit.

The last two-block complement argument also applies directly at every positive multiple $t$ of $m$, using $R=B^t$. The bound concerns a whole repeated word. It does not directly cover words with different extra prefixes or suffixes, or general integers. [OEIS A136863](https://oeis.org/A136863)
