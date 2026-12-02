# The 2-adic and 5-adic valuations of differences of solutions

Let $S$ consist of the nonnegative integers $x$ whose digits and whose square's digits belong to $D=\{0,1,4,7\}$. For nonzero integers $n$, let $v_p(n)$ denote the exponent of the prime $p$ in $|n|$. [OEIS A136863](https://oeis.org/A136863)

**Theorem.** For any distinct $x,y\in S$ we have $v_2(x-y)=v_5(x-y)$. If both final digits are nonzero, then $(x-y)/10^{v_2(x-y)}$ is 3 or 7 modulo 10.

**Proof.** A solution with nonzero units digit must end in 1, since the squares of 4 and 7 end in 6 and 9. Suppose both inputs end in 1. At their first differing position from the right, say $j\ge1$, let $\delta$ be the digit difference. Then $(x-y)/10^j\equiv\delta\bmod 10$ and $x+y\equiv2\bmod 10$. The square digits below position $j$ agree, so the difference of the digits at position $j$ is congruent to $2\delta$ modulo 10. Both $\delta$ and $2\delta$ must belong to $(D-D)\bmod 10=\{0,1,3,4,6,7,9\}$. The possible nonzero digit differences are $\pm1,\pm3,\pm4,\pm6,\pm7$; the second condition leaves only residues 3 and 7. Both are coprime to 10, giving the asserted equality.

Removing a common factor of 10 strips one trailing zero from both numbers and preserves membership in $S$. If the trailing-zero counts differ, after removing all common zeros the units digits are 0 and 1, so the difference is coprime to 10. For an input equal to zero use the same fact that the other input ends in 1 after stripping its zeros.

**Consequences.** A nonconstant three-term arithmetic progression in $S$ would give differences $d$ and $2d$. Multiplication by 2 increases only the 2-adic valuation, a contradiction. More generally, if $x-y=\lambda(z-w)\ne0$ for four members of $S$ then $v_2(\lambda)=v_5(\lambda)$, even for rational $\lambda$. Ratios 5 and $1/2$ are also ruled out.

For any two members, congruence modulo $2^k$, $5^k$ and $10^k$ are equivalent. Hence in an interval of $10^k$ consecutive integers the members of $S$ have pairwise distinct residues modulo $2^k$. The interval contains at most $2^k$ members; for general interval size $N\ge1$ this gives $2^{\lceil\log_{10}N\rceil}$. These restrictions still permit an isolated third solution with nonzero final digit.
