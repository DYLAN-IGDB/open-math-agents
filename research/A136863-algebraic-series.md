# An infinite series of admissible blocks and its square cannot be algebraic

Let $D=\{0,1,4,7\}$. One possible construction of integers $P(10^k)$ is to extend the low-degree block coefficients indefinitely and then try to terminate the construction.

**Theorem.** Let $P(z)=\sum_{n\ge0}a_n z^n$ have nonnegative integer coefficients. If every coefficient of $P$ and of $P^2$ has all its decimal digits in $D$, then $P$ is a polynomial or is transcendental over $\mathbb C(z)$. It suffices that no positive coefficient of either series begins with 2.

## A moving leading digit

Suppose a nonnegative real sequence satisfies
$$
 b_n=\rho^n n^\kappa\left(\sum_{j=1}^m c_j\lambda_j^n+o(1)\right),
$$
where $\rho>0$, the $\lambda_j$ are distinct complex numbers of modulus one, $c_j\ne0$, and $\kappa$ is real and nonzero. Infinitely many positive $b_n$ have leading significant digit 2.

Include the phases $\lambda_j^n$ and $\exp(2\pi i n\log_{10}\rho)$ in a single torus. Their orbit closure $H$ is a compact group, and every tail of the orbit is dense in $H$. On this group, $F(v)=\sum_jc_jv_j$ is real and nonnegative, by taking subsequences tending to each point and using the asymptotic formula. It is not identically zero, since its first $m$ values would then force $c_j=0$ by the Vandermonde determinant.

Near a point where $F>0$, choose a neighborhood $O$ on which $F$ is bounded away from zero and $\tau+\log_{10}F$ lies in an arbitrarily short arc centered at $\gamma$, where $\tau$ is the last circular coordinate modulo one. If $R$ is the orbit rotation, the sets $R^{-j}O$ for $j\ge0$ cover $H$. A finite subcover yields $K$ such that every $K+1$ consecutive indices include a return to $O$.

Choose $\beta$ so that $\beta+\gamma$ is the midpoint of $(\log_{10}2,\log_{10}3)$ modulo one. Take $x\to\infty$ with $\kappa\log_{10}x\equiv\beta\pmod1$, using negative winding numbers if $\kappa<0$. Choose a return $n\in[\lceil x\rceil,\lceil x\rceil+K]$. Then $\kappa(\log_{10}n-\log_{10}x)\to0$. The positive lower bound on $F$ ensures that the error after taking logarithms also tends to zero. With the initial arc sufficiently short, $\{\log_{10}b_n\}$ belongs to $(\log_{10}2,\log_{10}3)$, as claimed.

## Squaring an algebraic function

Suppose $P$ is algebraic and not a polynomial. Its power series converges near zero, and its infinitely many nonzero integer coefficients give its radius of convergence $0<R\le1$. There are finitely many singularities on the circle of convergence, each with a convergent Newton–Puiseux expansion. Let $\alpha$ be the smallest exponent among the genuinely singular powers, those whose exponents are not nonnegative integers. A term $c(1-z/\zeta)^\alpha$ contributes the leading coefficient asymptotic
$$
 \frac{c}{\Gamma(-\alpha)}\,\zeta^{-n}n^{-\alpha-1}.
$$
Combining the singularities gives the previous asymptotic with $\rho=R^{-1}$ and $\kappa=-\alpha-1$. Different singularities give distinct phases, so no uniqueness assumption on a dominant singularity is needed. See the algebraic-function and multiple-singularity transfer theorems. [Flajolet and Sedgewick, sections VI.5 and VII.7](https://algo.inria.fr/flajolet/Publications/book.pdf) · [Authors' lecture notes](https://algo.inria.fr/flajolet/Publications/FlSe01.pdf#page=71)

If $\kappa\ne0$, positive coefficients of $P$ must begin with 2 infinitely often. Thus $\alpha=-1$. At some dominant singularity the expansion begins with $c(1-z/\zeta)^{-1}$, $c\ne0$, possibly followed by fractional powers. No other dominant singularity has a more negative power. Squaring gives the noncancelling term $c^2(1-z/\zeta)^{-2}$. The square is analytic inside the same circle and still singular on its boundary, so its radius is $R$ and its least singular exponent is $-2$. Now $\kappa=1$, forcing infinitely many coefficients of $P^2$ to begin with 2. This proves the theorem.

This obstruction includes rational generating functions. Finite polynomials remain possible: one with at least two nonzero coefficients and admissible coefficients in its square would, on substitution of a sufficiently large power of ten, give a counterexample to the integer conjecture after trailing zeros are removed. [Original problem](https://oeis.org/A136863)
