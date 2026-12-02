# Leading constraints when nonzero digits are isolated

Let $v>1$ have nonzero units, and suppose $v,v^2$ use $D=\{0,1,4,7\}$ and $v$ has no adjacent nonzero digits. Let $h$ be the leading exponent, $a$ the first positive nonzero exponent, and $b$ the distance from the leading digit to the next nonzero digit. Count distances from the leading digit, starting at zero; supply zeros beyond the units.

**Proposition.** The two highest nonzero digits are 1 and 7. The input digit at distance $2b-1$ is 1 and that at distance $2b$ is zero. Between the leading 1 and this forced internal 1 all nonzero digits are sevens. In combination with the low-end constraints, $h\ge2(a+b)$. If there are exactly three ones, equality holds and all other nonzero digits are sevens. [Low-end proof](./A136863-gaps.md)

A leading 7 gives $7\le v/10^h<70/9$, with square integer part between 49 and 60, all forbidden. A leading 4 is followed by zero and the nonadjacency condition gives $4\le v/10^h\le4+7/99$, whose squares begin with 16. Hence the leading digit is 1.

Write $v/10^h=1+s,\ s=10^{-b}(d+\varepsilon)$, with $d\in\{1,4,7\}$ and $b\ge2$. The zero after $d$ and nonadjacency give $0\le\varepsilon\le7/99$. The excess of $10^b(1+s)^2$ above $10^b+2d$ is $2\varepsilon+(d+\varepsilon)^2/10^b<1$. Thus $2d\bmod10$ must be allowed, giving $d=7$.

Let $X=\lfloor10^{2b}s\rfloor,\ f=10^{2b}s-X$. Truncation of the square at distance $2b$ gives
$$
 10^{2b}+2X+C,\qquad C=\lfloor(7+\varepsilon)^2+2f\rfloor.
$$
Since $(7+\varepsilon)^2<50$ and $f\le70/99$, we have $C\in\{49,50,51\}$. The truncation is admissible, since $b\le h$. Write $B$ for the units of $X$. If $B\ne0$, the tens digit of $X$ and its following fractional digit are both zero. Thus $f\le7/99$, giving $C\le50$. For $B=1,4,7$, the tens of $2B+C$ are 5 or 6. Consequently $B=0$. Now $C=49$ has forbidden units. For $C=50,51$, if $A$ denotes the tens of $X$, the output tens are $(2A+5)\bmod10$, allowed only for $A=1$. This fixes the two positions asserted.

Every digit of $2s$ is at most 8: doubling isolated digits produces one- or two-digit blocks that do not overlap. Since $s^2<50\cdot10^{-2b}$, adding it can propagate a carry at most as far as distance $2b-2$; a digit at most 8 cannot propagate a further incoming 1. At each nonzero input position at distance 1 through $2b-3$, the corresponding square digit is therefore the units digit of its double, so the input digit must be 7. Distance $2b-2$ is adjacent to the forced 1 and is zero. The highest internal 1 has exponent $h-2b+1$, and the lowest has exponent $2a+1$. This proves the inequality and its equality case.

## Finite certificates for the initial zero run

For a prefix $P$ the remaining tail, at the scale of $P$, is at most $r=7/99$ when the last digit is nonzero or $r=70/99$ when it is zero. The truncated square of any admissible descendant must therefore be an allowed integer in $[P^2,(P+r)^2]$. The exact test computes the least admissible integer at least $P^2$ and prunes the entire branch if it exceeds the upper endpoint.

Starting from $10^b+7$ for every $2\le b\le16$, the prefix trees all became empty without finding an admissible square. For the largest tree, $b=16$, 280,975 prefixes were examined and the queue was empty by depth 115. Thus a nonadjacent counterexample must have $b\ge17$, with at least 16 zeros before its first 7. Run **python a136863_nonadjacent.py** to reproduce the calculation. Larger $b$ and the full nonadjacent family remain open.
