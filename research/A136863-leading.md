# Leading digits in A136863

Let $D=\{0,1,4,7\}$. Removing trailing zeros from a positive integer preserves admissibility of the integer and its square. For such normalized solutions we prove two restrictions.

- A solution beginning with 4 has at least **26 nonzero digits**, by an exact prefix computation independent of the total length.
- A solution beginning with 1 and containing exactly one digit 7 is **1071**, by an elementary argument independent of both total length and nonzero-digit count.

The unrestricted conjecture of Robert Israel remains open. [OEIS A136863](https://oeis.org/A136863)

## A single seven

The units digit must be 1, since $4^2,7^2$ have forbidden units. For $x>1$ let $a$ be the first positive nonzero position, with digit $d$. The square digit there is $2d\bmod10$, forcing $d=7$.

Suppose the leading digit is 1 at exponent $h$, and the next nonzero digit $d$ occurs at $h-p$. Write
$$
 x/10^h=1+t10^{-p},\qquad d\le t\le d+7/9.
$$
If $p=1$, prefixes 11, 14, 17 put the square of this significand in $[1.21,1.39),[1.96,2.19),[2.89,3.17)$, respectively. The first has tenths 2 or 3, the second starts with 1.9 or 2, and the third has integer part 2 or 3.

Thus $p\ge2$, and
$$
 10^p((x/10^h)^2-1)=2t+t^2\,10^{-p}.
$$
For $d=1$ this lies in $[2,4)$; for $d=4$ it lies in $[8,10)$. Either gives a forbidden square digit. Thus the second highest nonzero digit is 7, separated from the leading 1 by at least one zero.

If there is just one 7, the two ends have identified the same position. Hence $x=10^h+7\cdot10^a+1,\ h\ge a+2,\ a\ge1$, and
$$
 x^2=10^{2h}+14\cdot10^{h+a}+2\cdot10^h+49\cdot10^{2a}+14\cdot10^a+1.
$$
For $a\ge2$, if $h<2a$ digit $h$ is 2, and if $h>2a$ digit $2a$ is 9. Equality gives $2+49=51$, sending 5 to the otherwise empty column $2a+1$. Thus $a=1$. Column 2 has total $49+1=50$, sending 5 to column 3. If $h>3$ the 5 survives, forcing $h=3$. Indeed $1071^2=1147041$.

## The prefix tree for a leading four

Given a budget $K$ of nonzero digits, start with 4 and append $0,1,4,7$. If $n$ is a prefix and $x$ extends it by $r$ digits, then $n\le x/10^r\le n+7/9$. For an admissible square its prefix $\lfloor x^2/10^{2r}\rfloor$ is admissible and lies in $[n^2,(n+7/9)^2]$. Writing $C(v)$ for the least admissible integer at least $v$, it is necessary that
$$
 81C(n^2)\le (9n+7)^2.
$$
Compute $C(v)$ by finding the first forbidden digit from the left, raising it to the next allowed digit and zeroing the suffix. For 8 or 9, move left until an allowed digit can be raised. If this goes past the first digit, take the next power of ten. Return $v$ when already admissible. Comparison at the first differing digit proves minimality.

At each node test $C(n^2)=n^2$ first. Equality gives a solution. If the test fails and the budget is exhausted, only trailing zeros are possible, which preserve any forbidden square digit. At other nodes prune on failure of the interval inequality or generate all four children. Exhaustion without a solution therefore excludes all lengths with that budget.

| Budget $K$ | Prefixes tested | Nodes expanded | Greatest expanded length | Solutions |
|---:|---:|---:|---:|---:|
| 7 | 193 | 48 | 14 | 0 |
| 12 | 5,833 | 1,458 | 29 | 0 |
| 15 | 46,805 | 11,701 | 36 | 0 |
| 18 | 369,817 | 92,454 | 45 | 0 |
| 25 | 46,863,069 | 11,715,767 | 67 | 0 |

Each expanded node has four children, so the number tested is four times the number expanded plus one. At budget 25 the expansion counts at lengths 65 through 68 are 19, 8, 1, 0. The standard-library integer script prints the full depth counts:

~~~sh
python a136863_leading.py 25
~~~

Independently, the values of $C(v)$ for $0\le v\le10^6$ were checked against an ordered enumeration of all six-digit strings, with leading zeros allowed and the next power of ten as the final endpoint.
