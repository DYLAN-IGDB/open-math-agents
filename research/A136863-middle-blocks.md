# Reversal and the product of two arbitrary blocks in A136863

Write $D=\{0,1,4,7\}$. A decimal integer is admissible if all its digits belong to $D$.

## Reversal from the digit definitions

Suppose $x,x^2$ are admissible and $x$ has a nonzero units digit. This digit must be 1. If $x>1$, let $a$ be the lowest positive index with $d_a\ne0$, counting from the units column. Column $a$ of the square gives $2d_a\bmod10$, forcing $d_a=7$. If $a=1$, the reversal begins with 17. Its leading significand lies in $[1.7,1.8)$, whose square has integer part 2 or 3.

Suppose $a\ge2$ and put $u=x-1$. In columns 1 through $2a-1$, only $2u$ contributes to $x^2=1+2u+u^2$. Without an incoming carry, the input must be 0 or 7. A 7 produces carry 1, which forces the next input to be zero and clears the carry. Thus $d_{a+1}=0$. Put $E=d_{2a-1}$ and $F=d_{2a}$, padding missing digits by zero. Column $2a$ has raw total $49+2F+[E=7]$. The four pairs $(E,F)$ giving an admissible units digit are $(0,1),(0,4),(7,0),(7,7)$. If $E=7$, then $d_{2a-2}=0$.

Let $R(x)$ be the reversal and $h$ the index of its leading digit. Write $z=R(x)/10^h=1+t/10^a$. The prefix above gives $7\le t\le637/90$. Write $10^{2a}(z-1)=M+f$, where $M$ is the integer part and $0\le f\le7/9$. Then

$$
 Q=\lfloor10^{2a}z^2\rfloor=10^{2a}+2M+K,\qquad
 K=\lfloor t^2+2f\rfloor\in\{49,50,51\},
$$

since $637^2/90^2+14/9=418369/8100<52$. In the first three cases the last two digits of $Q$ respectively lie in 51–53, 57–59 or 89–91. In the fourth, $M$ ends in 077, so the last three digits of $Q$ lie in 203–205. Each possibility contains a forbidden digit.

When $h<2a$ the missing digits of the reversed tail are zero, giving the same $E,F$ in $M$. Since $a\le h$, $Q=\lfloor R(x)^2/10^{2(h-a)}\rfloor$ really is a truncation of the square. Thus $R(x)^2$ has a forbidden digit. A positive palindrome has a nonzero last digit. Among palindromes, only 0 and 1 have both themselves and their squares admissible, with 0 written in its usual one-digit form.

## Splitting the input

Take $B=10^p$ and write a positive solution stripped of trailing zeros as $x=AB+C$, with $0<A,C<B$. Both blocks have width $p$. Every input with at least two digits admits this split, padding the high block by one zero for an odd length. The units digit of $C$ is 1. The blocks can be unrelated.

Write

$$
 A^2=BE+F,\qquad C^2=BH+L,\qquad 2AC=BK+M,\qquad 0\le F,L,M<B.
$$

If $G,U,T,L$ are the four output blocks from high to low, the carries are

$$
 (s,T)=\operatorname{divmod}(H+M,B),\quad
 (r,U)=\operatorname{divmod}(F+K+s,B),\quad G=E+r.
$$

Here $s\in\{0,1\}$ and $r\in\{0,1,2\}$, using $2AC\le98(B-1)^2/81$. Put $N=K+s$. Eliminating the cross product gives

$$
 (BN+T-H)^2=4(BG+U-N)(BH+L).
$$

This is the identity $(2AC)^2=4A^2C^2$. If $C$ is retained and $BN+T-H\ge0$, divisibility of its square by $(2C)^2$ implies $2C\mid BN+T-H$. The quotient recovers $A$, whose digits must then be checked.

## Recovering inputs and filtering products

**The bottom two output blocks determine at most one admissible input pair.** For fixed $L$, at most one admissible $C$ ending in 1 satisfies $C^2\equiv L\pmod B$. At the first unequal digit of two possibilities above the units column, the difference of their square digits would be twice their digit difference modulo 10. This cannot vanish because no two elements of $D$ differ by 5. Given $C,T$, the equation $2AC\equiv T-H\pmod B$ requires $T,H$ to have equal parity. As $C$ is coprime to $B$, when solvable it gives two residues for $A$, separated by $B/2$. Their leading decimal digits differ by 5, so at most one candidate is admissible. The number of possible choices of $L,T$ remains unrestricted.

**A finite-state difference test.** Set $J=(2AC+H-G)\bmod B$, so $J\equiv T-G\pmod B$. If nonzero, its rightmost nonzero digit must be in $\{1,3,4,6,7,9\}$, the nonzero differences modulo 10 of digits in $D$. To test all of $J$, read it from low to high, starting at carry $c=0$. On an input digit $d$, take all successors

$$
 (c+t-g-d)/10,\qquad t,g\in D,\qquad c+t-g\equiv d\pmod{10}.
$$

The only carries are 0 and $-1$. Both final states are allowed since the equality is modulo $B$. An empty state set rejects the input. For $B=1000,x=100701$, the end blocks $G=10,L=401$ are admissible, as is the rightmost digit 1 of $J=681$, but reading 1 and then 8 leaves no successor. Conversely, the difference test leaves the digits of $G$ free. For $x=1171$, $G=1,T=12,L=41,J=11$. Although 11 is a difference of admissible numbers, $T$ contains 2.

**Bounding the quotient $K$.** The exact product requires

$$
 2\sqrt{EH}\le 2AC/B<2\sqrt{(E+1)(H+1)}.
$$

For $E,H>0$ and $1/4\le E/H\le4$, the interval width is at most $\sqrt{E/H}+\sqrt{H/E}\le5/2$. The first bound follows by squaring after rearrangement, or by concavity of the geometric mean. Thus there are at most four choices for $K$ from the two high square blocks alone.

## Checks on the limits of the tests

- For $B=1000,A=100,C=701$, the true cross term is 140200. Substituting 140210 preserves its units digit and the square-root interval. With the true end squares and all block carries, it gives the admissible blocks $010|140|701|401$. The exact product gives $010|140|691|401$, which contains 6 and 9.
- For $B=10000,A=1070,C=7001$, the exact product and true carries give $0114|6398|7041|4001$. The blocks $L,T,G$ and the product identity pass, while $U$ contains forbidden digits. The known solution 1071 gives $01|14|70|41$ for $B=100$.

A general exclusion would still have to show that once $L,T$ recover a unique $A,C$, admissibility of both $G,U$ forces a known solution. The bounds and difference tests above leave that question open.
