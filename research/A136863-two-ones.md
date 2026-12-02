# Four leading positions, reconstruction of a middle block, and solutions with at most two 1s

Let $D=\{0,1,4,7\}$. An admissible integer and its square both use only $D$. If an admissible nonnegative integer contains no 4 and at most two 1s, then it is $0$, $10^j$, or $1071\cdot10^j$ ($j\ge0$). There is no limit on the number or placement of 7s. Conversely $1071^2=1147041$.

## Restrictions measured from the leading 1

Normalize by stripping trailing zeros. Suppose $x>1$ has highest exponent $h$ and leading digit 1. Write $x/10^h=1+s$, $s=t10^{-b}$, where $b$ is the distance to the next nonzero digit $d$, and $d\le t\le d+7/9$. Pad beyond the units digit with zeros. Then $b\ge2,d=7$. Indeed, prefixes 11, 14 and 17 give squares in $[1.21,1.39),[1.96,2.19),[2.89,3.17)$ respectively, each forcing a forbidden digit. For $b\ge2$ the expression $10^b((1+s)^2-1)=2t+10^{-b}t^2$ has integer part 2 or 3 for $d=1$, and 8 or 9 for $d=4$.

**Four positions.** At least one input position at distance $b+1,2b-2,2b-1,2b$ from the top contains 1 or 4. The highest 7 cannot be immediately followed by 7, and 77 cannot start at any distance $q\le2b-3$.

If the highest 7 is followed by 7 then $7.7\le t\le7+7/9$ and $15<2t+10^{-b}t^2<17$. Hence for the four-position claim only digit 0 at $b+1$ needs consideration. Now $7\le t\le7+7/90$. Put $A=\lfloor10^{2b}s\rfloor$, $f=\{10^{2b}s\}$. Then
$$
 \lfloor10^{2b}(1+s)^2\rfloor=10^{2b}+2A+K,\qquad
 K=\lfloor t^2+2f\rfloor\in\{49,50,51\}.
$$
This truncation has only legal digits. With $F,E,J$ the three input digits at $2b-2,2b-1,2b$, its last three digits are $200F+20E+2J+K\bmod1000$. Suppose $F,E,J\in\{0,7\}$. For $(E,J)=(0,0),(0,7),(7,0)$ the final two digits come from 49–51, 63–65, 89–91 respectively; none is legal. For $(7,7)$ the part $20E+2J+K$ is 203–205, making the hundreds digit 2 or 6. Finally, if 77 starts at $q\le2b-3$, then
$$
 1.4\le2\{10^q s\}+10^q s^2\le14/9+(7+7/9)^2/1000<2.
$$
The first 7 gives square digit $(14+1)\bmod10=5$.

## Classification allowing arbitrarily many internal 7s

The units digit of a normalized solution is 1. Leading 7 would give square integer part in 49–60 after scaling, all forbidden. Under our digit hypotheses a nontrivial solution therefore begins and ends in 1; all internal nonzero digits are 7. Let $a$ be the lowest exponent of a 7.

Suppose there are at least two 7s. The highest is followed by 0, since the units digit is farther away. If $h>2b$ all four positions above are internal and none is 1 or 4. Thus $h\le2b$. In particular adjacent 7s whose higher exponent $i$ is at least 3 are impossible: their starting distance is $h-i\le2b-3$.

Suppose $a\ge2$ and $h>2a+1$. Write $x=1+w$. At positive positions below $2a$ only $2w$ contributes. A 7 emits carry 1; another 7 would yield forbidden 5, whereas a 0 exhausts the carry. Thus $d_{a+1}=0$. If $d_{2a-1}=0$, column $2a$ totals 49 or 63, both illegal. Hence $d_{2a-1}=7$. If $d_{2a}=0$, the total is 50, emitting 5. Column $2a+1$ has no raw term from $w^2$ (only $a,a+1$ could contribute); its total of 5 or 19 is illegal. This forces adjacent 7s with higher exponent $2a\ge4$. If instead $h\le2a+1$, the highest 7 has exponent $h-b\le\lfloor h/2\rfloor\le a$, leaving at most one.

For $a=1$ and $h\ge5$, if $d_2=0$, the thousands digit of $71^2=5041$ becomes 5 or 9 upon adding digit 0 or 7 at 3. If $d_2=7$, the adjacent-7 condition forces $d_3=0$; in $771^2=594441$ the digit at exponent 4 becomes 9 or 3 after the new contribution. If $h\le4$, two internal 7s would have to occupy exponents 1 and 2 because $b\ge2$, again forbidden at the highest 7.

With exactly one 7, $x=10^h+7\cdot10^a+1$, $h\ge a+2$. For $a\ge2$, if $h<2a$ digit $h$ of the square is 2; if $h>2a$ digit $2a$ is 9; if $h=2a$ the total $49+2=51$ leaves digit 5 at $2a+1$. Thus $a=1$. The total at 2 is $49+1=50$, leaving an unrepairable 5 at 3 if $h>3$. Hence $h=3$. If there is no internal 7, a nontrivial solution lacks the required first positive digit 7. This proves the classification.

## Bounds on both end gaps for arbitrary solutions

The following arguments allow all four digits. Every normalized solution other than 1 and 1071 has $h\ge2a+2$, and if it begins in 1 it has $h>2b$. For $1\le q\le2b-3$ the earlier estimate gives $c=\lfloor2\{10^q s\}+10^q s^2\rfloor\in\{0,1\}$. The output $(2d+c)\bmod10$ rules out $d=1,4$. If $h\le2b$ this covers every internal position of exponent at least 3. The lowest two positive positions also admit only 0 or 7: after determining digit 1, the hundreds digits of both $1^2$ and $71^2$ are zero. The preceding classification now applies.

At the low end, $[a,2a-1]$ contains only zeros and nonadjacent 7s by doubling. If $h<2a$ the top would be 7. At $h=2a$, leading 4 lacks its required following 1, and leading 1 is already classified. At $h=2a+1$, leading 1 must have following 0, again classified. Leading 4 requires prefix 414 or 417 to give the square prefix 17. Digit $2a-1$ is in the doubling range and would have to be 7, making column $2a$ total $49+2\cdot1+1=52$.

First prove $h\ge2(a+b)-1$ for a new leading-1 solution. For $a\ge2$, $d_{a+1}=0$. Put $E=d_{2a-1},J=d_{2a}$. Testing $49+2J+[E=7]$ modulo ten leaves $(E,J)=(0,1),(0,4),(7,0),(7,7)$. In the first three cases carry 5 and absence of a positive-pair event at $2a+1$ force $d_{2a+1}=1$. The last case gives adjacent 7s at $2a-1,2a$. The same dichotomy holds at $a=1$: $d_2=0$ forces $d_3=1$, while $d_2=7$ gives 77. If $h\le2a+2b-2$, digit $2a+1$ is internal and at distance at most $2b-3$, so cannot be 1. For 77 beginning at $q\le2b-2$, the slightly weaker bound
$$
 1.4\le2\{10^q s\}+10^q s^2\le14/9+(7+7/9)^2/100<3
$$
gives carry 1 or 2, hence square digit 5 or 6. This excludes the other branch.

If equality $h=2a+2b-1$ holds with $a\ge2$, the only possible triple is $(d_{2a-1},d_{2a},d_{2a+1})=(7,7,4)$. In the first three branches the 1 at $2a+1$ is at distance $2b-2$, with next digit at most 4. Its carry is below 2 since $2(4/10+7/90)+(7+7/9)^2/100<2$, so its square digit fails. The remaining branch sends carry 6 from $2a$, giving 4 or 7 at $2a+1$; another 7 would start forbidden 77 at distance $2b-2$. The shallow restrictions from both ends cover every other internal position. The input therefore contains just this one 4, with every other internal nonzero digit a 7.

## Reconstructing the second block from the third

With $B=10^a$ write $x=1+BU+B^2 V$, $0<U<B$. The units digit of $U$ is 7, and the rest are zeros and isolated 7s because the corresponding square block is $2U\bmod B$. Put $c=\lfloor2U/B\rfloor$. The next square block is $(U^2+2V+c)\bmod B$. Legality of its units digit $(49+2V+c)\bmod10$ forces $c=0$ when $V$ ends in 1 or 4 and $c=1$ when it ends in 0 or 7. Given $V\bmod B$, there is at most one $U$. At the first differing digit $m$ of two choices, the difference is $\pm7$. Multiplying by $U+U'$ shows that their square block digits there differ by $\pm98\bmod10$, impossible for digits in $D$. Trying 0 and 7 successively thus reconstructs the block without fixing any square digits in advance.

## Excluding the boundary, giving $h\ge2(a+b)$

Suppose $h=2a+2b-1$. If $a=1,d_2=0$ the forced $d_3=1$ is at distance $2b-2$ followed by 0, so its carry is at most 1. If $a=1,d_2=7$, the thousands digit of $771^2$ is 4, forcing $d_3=0$. For $b=2$ this would be the highest 7. For $b=3$ the highest 7 is followed by this zero; for $b\ge4$ its next digit is in the shallow range and cannot be 7. Hence $K\in\{49,50,51\}$ and the digits $0,7,7$ at distances $2b-2,2b-1,2b$ give a truncation ending in 203, 204 or 205.

For $a\ge2$ we already know the three digits in descending exponent order are $4,7,7$. Exponent $2a+2$ is at distance $q=2b-3$. Its tail starts with $.477$ and $10^qs^2=t^2/1000\ge.049$, so $1<2\{10^qs\}+10^qs^2<2$. Its digit is 0 or 7 and carry 1 rules out 7. When $b=2$ the highest 7 would coincide with the 4; when $b=3$ it would coincide with this 0. For $b\ge4$ the highest 7 is followed by zero. The truncation with digits $4,7,7$ ends in $(954+K)\bmod1000$; only $K=50$ works.

The block $U$ begins and ends in 7, so $c=1$. The top exponent of $V$ is $j=h-2a=2b-1\ge7$. It begins 10, ends 047, and all other internal 7s are isolated. Therefore
$$
 K_0=7^2+2V+1=144+2(V-47)=2\cdot10^j+L,\quad 0\le L<10^j,
$$
where $L$ is legal: doubling the isolated internal 7s gives disjoint 14s and the only forbidden digit is the 2 at $j$. Inserting a new 7 at position $m$ of $U$ first affects digit $m$ of $U^2$ by $98\equiv8\bmod10$. Since $(D+8)\cap D$ is empty modulo 10, the next 7 must be at the lowest current bad digit, up to the block end. Starting at $U=7$ this forces a 7 at $j$, since there must be another at its highest position. The term $98\cdot10^j$ repairs the initial 2 to $10^{j+2}$ and adds $49\cdot10^{2j}$. If another 7 is needed it must be at $2j$, giving
$$
 L+10^{j+2}+147\cdot10^{2j}+98\cdot10^{3j}+49\cdot10^{4j}.
$$
The blocks are disjoint. The first bad digit is 8 at $3j$, and adding 8 modulo 10 would still be forbidden. Hence $a-1$ is $j$ or $2j$. In either case the gap below the 7 at $2a-1=h-2b$ is exactly $j$, giving $f=\{10^{2b}s\}\le(7+7/9)10^{-7}$.

If $b=4$, the highest 7 is followed by 0,4, so $t<7.05$; if $b=5$ it is followed by 0,0, so $t<7.01$. For $b\ge6$ its first following digit is 0, and its next two are 0 or 7 but cannot both be 7. Hence $t\le7+7/100+7/9000<7.071$ in this case as well. Now $t^2+2f<(7.071)^2+2(7+7/9)10^{-7}<50$, contradicting $K=50$. This proves the bound for arbitrary length.

## Reconstruction at any digit 7

Let $B=10^p$ and write $x=A+BU+B^2V$, $0<A<B$, $0\le U<B$, with $A$ ending in 1 and $U$ in 7. Put $H=\lfloor A^2/B\rfloor$, $c=\lfloor(H+2AU)/B\rfloor$. The square blocks beginning at $p,2p$ are $(H+2AU)\bmod B$ and $(U^2+2AV+c)\bmod B$. Given $A,V\bmod B$ and $c$, at most one admissible-digit $U$ ending in 7 makes both blocks legal. At a first differing digit with difference $\delta$, the output differences are $2\delta$ and $4\delta$ modulo 10. For $|\delta|\in\{1,3,4,6,7\}$ at least one is 2 or 8, impossible. In general the joining carry must be specified; when the low block is 1 the next input block's units digit already determines it.
