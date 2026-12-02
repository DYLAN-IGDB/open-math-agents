# The unique periodic tangent at a leading 1071 and the resulting middle carry

Let $D=\{0,1,4,7\}$. A solution is a number whose digits and square digits belong to $D$. Use trailing zeros for terminating decimals. Strip all trailing zeros from the integer $x$, so its units digit is 1. Suppose it starts with 1071 and has a further $m$ digits:

$$
 x=1071\cdot10^m+Z,\qquad 0<Z<10^m.
$$

Number the following positions starting at 1. Let $e$ be the first nonzero position, so $Z=10^{m-e}t$ with $1\le t<10$. Position $e+j$ gives fractional digit $j$ of $t$ for $j\ge1$.

**A repeated segment.** For $e\ge8$ and $m\ge2e-1$, agreement with $470470470\ldots$ from position $e$ through $m-e+7$ inclusive rules out a solution. The last $e-7$ digits may be arbitrary elements of $D$ ending in 1. Both the matched length and the length left free can grow without bound.

**A forced digit 1.** If $e\ge8$ and $m\le3e-7$, any solution must contain a 1 between positions $e$ and $2e$, inclusive. Positions beyond the integer are read as zeros. The other digits may use all of $D$.

**A longer free suffix.** If $e\ge11,\ m\ge2e$, agreement from $e$ through $m-e$ already excludes a solution, leaving the entire final $e$ digits free. Consequently $e\ge11,\ m\le3e$ forces a 1 between $e$ and $2e$.

## The exact tangent classification

A positive real $t$ with digits in $\{0,4,7\}$ and $2142t$ with digits in $D$ must have the form

$$
 t=10^kR,\qquad R=4700/999=4.704704704\ldots,\quad k\in\mathbb Z.
$$

Conversely $2142R=10077.477477\ldots$, so every such $t$ works.

Scale to $1\le t<10$. Leading digit 7 would give $14994\le2142t\le16660$, an interval containing no admissible integer part. Thus $t$ begins with 4. Let $P=\lfloor10^jt\rfloor$ after fractional digit $j$, and extend by $d$ to $P'=10P+d$. The product truncated at this new precision is in $[2142P',2142P'+1666]$, since $2142(7/9)=1666$. The table gives the least nonnegative distance from $2142P'$ to an integer with admissible last five digits, cycling from 99999 to 00000.

| State of $P$ | $d=0$ | $d=4$ | $d=7$ |
|---|---:|---:|---:|
| Initial 4 | 14320 | 5752 | 26 |
| Initial 47 | 260 | 1692 | 18266 |
| Ends in 470, or 0470 if longer | 2600 | 1032 | 17606 |
| Ends in 4704 | 10320 | 1752 | 26 |
| Ends in 7047 (including 47047) | 260 | 14692 | 8266 |

Only $P\bmod10^4$ affects the last five digits of $2142(10P+d)$. Exactly one choice in each row has distance at most 1666, forcing the cycle $4,7,0$. Every rejected choice has distance at least 1692.

## How long the square follows the tangent

Now allow all four digits in $x$. Put

$$
 K=2142t+10^{-e}t^2,\qquad
 (1071+10^{-e}t)^2=1071^2+10^{-e}K.
$$

For $e\ge5$ we have $0<K<10^e$, so every digit of $K$ must be admissible for a solution. Leading digit 1 in $t$ would put $\lfloor K\rfloor$ between 2142 and 3809, and leading digit 7 between 14994 and 16661. Neither interval has an admissible integer. Thus $t$ starts with 4. A next digit 0, 1 or 4 gives respectively $8568\le K<8735,\ 8782<K<8949,\ 9424<K<9592$, also impossible. The next digit must be 7.

A first new nonzero digit 7 is impossible even at $1\le e\le4$. Set $P=1071\cdot10^e+7$. The truncated square must be an admissible integer in $[P^2,(P+7/9)^2]$. The least admissible integers at or above the four lower endpoints are 117000000, 11474000000, 1147070000000 and 114704400000000. The floors of the corresponding upper endpoints are 114870760, 11472076060, 1147057660060 and 114704266600060. This excludes 7 as the first new nonzero digit of any solution beginning with 1071, including real decimals.

If $e\ge5$ and positions $e,\ldots,2e$ contain no 1, those $e+1$ digits equal the beginning of $470470\ldots$. Indeed $t<43/9$, so $t^2<23$. At fractional position $j\le e$, writing $P=\lfloor10^jt\rfloor$, we have $2142P\le\lfloor10^jK\rfloor<2142P+1666+23$. As $1666+23<1692$, the rejected choices in the table remain impossible through those positions.

## An exact carry from the high end

Write $d=m-2e,\ B=10^m$. The middle carry is

$$
 H=\lfloor Z^2/B\rfloor=\lfloor10^d t^2\rfloor .
$$

For $d\ge0$, suppose $t$ agrees with $R$ in its integer digit and first $r=d+7$ fractional digits. Then

$$
 10^d|t^2-R^2|\le(t+R)(7/9)10^{d-r}<8\cdot10^{-7}<1/998001 .
$$

The reduced fraction $R^2=22090000/998001$ has denominator coprime to 10 and greater than 1. Hence $10^dR^2$ is at distance at least $1/998001$ from an integer, and $H=\lfloor10^dR^2\rfloor$. For $d=-1$ the initial digits 47 alone give $H=\lfloor t^2/10\rfloor=2=\lfloor R^2/10\rfloor$.

No such $H$ is compatible with the last fifteen digits. In fact, writing $Z^2=HB+L,\ 0\le L<B$, gives

$$
 x^2=1071^2B^2+(2142Z+H)B+L.
$$

Both $Z^2\bmod B$ and $(2142Z+H)\bmod B$ must have admissible padded $m$-digit expansions. The hypotheses give $m\ge15$.

For $d=-1,0,\ldots,14$, take the rational floor directly. For $d\ge15$ put $r=22090000\cdot10^{d-15}\bmod998001$; then $H\bmod10^{15}=\lfloor10^{15}r/998001\rfloor$. There are exactly 2997 phases: the order of 10 modulo 999 is 3, and $10^{3j}=(1+999)^j\equiv1+999j\pmod{999^2}$, giving order $3\cdot999$ modulo $999^2$.

Start each phase at $Z_0=1$, requiring $(2142+H)\bmod10\in D$. At each additional position try the four admissible input digits and check the newly fixed digit of both $Z^2$ and $2142Z+H$. Higher digits cannot alter it. The counts of surviving phases for widths 1 to 15 are

    1198, 719, 468, 242, 183, 96, 66, 42, 23, 18, 10, 9, 7, 3, 0.

The three penultimate cases below all fail for each fifteenth digit 0, 1, 4 or 7.

| $d\bmod2997$ | Last 15 digits of $H$ | Unique last 14 digits of $Z$ |
|---:|---:|---:|
| 1726 | 381502623744865 | 14000707000001 |
| 1924 | 375496617738859 | 77700707000001 |
| 2833 | 075196317438559 | 77700707000001 |

For $d=-1,0,\ldots,14$, the first widths with no suffix are

    4, 5, 1, 1, 1, 2, 1, 1, 1, 5, 6, 1, 1, 1, 3, 7.

For example, $H=2$ successively leaves only 1, 01, 001 and then no suffix. For $H=22$ the survivors are 1, 71, 071, 1071 and then none. The [integer verifier](./a136863_periodic_contact.py) checks the phases and the tangent table.

The required final match is $e+(d+7)=m-e+7$, which proves the first exclusion. For the forced 1, if $m\le2e$, the units digit 1 already lies in the stated range. If $2e<m\le3e-7$ and there were no 1, the tangent would force agreement through $2e\ge m-e+7$, a contradiction.

## Leaving the final $e$ digits free

Now require agreement only through the integer digit and first $d=m-2e$ fractional digits of $t$. Then $10^d|t^2-R^2|<8$, so the true carry differs from $H_0=\lfloor10^dR^2\rfloor$ by at most 8. Here $m\ge22$, permitting a check of 21 low digits.

For $d=0,\ldots,20$ the 17 possible errors give 357 cases, all rejected by width 13. For $d\ge21$, use the 2997 phases of the 21-digit rational window and add each error. Among the 50,949 cases, the numbers remaining at widths 14 through 21 are 44, 15, 14, 14, 14, 4, 4, 0. Addition modulo $10^{21}$ is valid even if an error changes a higher digit. The final section of the verifier checks these cases. If $m\le3e$, absence of 1 through position $2e$ forces the entire required periodic segment and gives the last corollary.

These exclusions allow both segment lengths to be unbounded. Integers departing earlier from the period by using 1 remain unclassified, and A136863 remains open.
