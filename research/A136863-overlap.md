# A two-ended decimal search for A136863

Let $D=\{0,1,4,7\}$. Among all positive integers of at most 66 digits with trailing zeros removed, only 1 and 1071 have both the integer and its square written entirely with $D$. The search treats every length separately and permits arbitrary positions and numbers of nonzero digits. Robert Israel's verification recorded on OEIS covered numbers up to $10^{30}$. Larger lengths remain open. [OEIS A136863](https://oeis.org/A136863)

## Matching the ends

For a target length $n\ge3$, choose $n/2<k<n$. The first and last $k$-digit blocks overlap in $o=2k-n$ digits. Generate candidate blocks independently, allowing leading zeros in the low block. Match its first $o$ digits to the last $o$ of the high block. Every solution occurs in the two lists and each match reconstructs a unique integer.

**Low block.** A normalized root must end in 1. For an $\ell$-digit suffix $s$, write $s^2=10^\ell q+r$ where $0\le r<10^\ell$ already has admissible digits. On prepending $d\in D$, the new square digit is $(q+2ds)\bmod10$ and the new quotient is

$$
 \left\lfloor(q+2ds)/10\right\rfloor+d^2\,10^{\ell-1}.
$$

These recursions give all possible low blocks exactly.

**High block.** For an $\ell$-digit prefix $p$, put $P=10^{\ell-1}$. Including the unknown suffix as a fractional part gives $p\le z\le p+7/9$. For a solution, $\lfloor z^2/P\rfloor$ is an admissible integer prefix of its square. Retain admissible integers in

$$
 [\,\lfloor p^2/P\rfloor,\ \lfloor(p+7/9)^2/P\rfloor\,].
$$

Leading digits $1,4,7$ respectively yield possible square prefixes $\{1\},\{17\},\varnothing$. Appending an input digit adds one place of precision to the quotient, so extend each retained square prefix by an admissible digit and filter against the new interval. Interval intersection may keep extra candidates but includes every true solution.

The C++ implementation keeps $r=p^2\bmod P$. For $p'=10p+d$,

$$
 \lfloor p'^2/(10P)\rfloor=10\lfloor p^2/P\rfloor+
 \lfloor(100r+20pd+d^2)/(10P)\rfloor.
$$

With $r'=p'^2\bmod(10P)$, the difference of the new integer endpoints is

$$
 \left\lfloor\frac{r'+p'+\lfloor(5p'+5)/9\rfloor}{10P}\right\rfloor,
$$

by expanding $(p'+7/9)^2$. A bit mask records the survivors in an interval of width less than ten. For $k\le38$ the quantities used by these optimized recurrences are below $2^{128}$.

**Nine middle digits.** For a match $x=H10^k+s$ and $k\ge9$,

$$
 \lfloor x^2/10^k\rfloor\bmod10^9
   =(\lfloor s^2/10^k\rfloor+2Hs)\bmod10^9.
$$

The implementation uses this filter only when the nonoverlapping portion also has at least nine digits. Survivors are squared in arbitrary precision and all digits checked. Short inputs go directly to the complete check. The only one-digit solution is 1. The two-digit candidates $11,41,71$ have squares $121,1681,5041$, all forbidden.

## Counts and reproduction

| Length $n$ | Digits at each end $k$ | Low candidates | High candidates | Matches | Full square checks | Solutions |
|---:|---:|---:|---:|---:|---:|:---|
| 4 | 3 | 4 | 4 | 2 | 2 | 1071 |
| 30 | 18 | 2,862 | 7,439 | 5,581 | 40 | none |
| 36 | 22 | 19,115 | 48,142 | 15,167 | 102 | none |
| 40 | 24 | 49,237 | 123,651 | 95,288 | 292 | none |
| 60 | 36 | 13,923,589 | 34,833,978 | 29,042,610 | 18,864 | none |
| 61 | 37 | 22,280,656 | 55,731,647 | 18,648,779 | 17,353 | none |
| 62 | 37 | 22,280,656 | 55,731,647 | 74,206,909 | 39,562 | none |
| 63 | 38 | 35,640,841 | 89,206,482 | 47,667,627 | 31,188 | none |
| 64 | 38 | 35,640,841 | 89,206,482 | 189,895,418 | 78,698 | none |
| 65 | 38 | 35,640,841 | 89,206,482 | 758,997,632 | 256,130 | none |
| 66 | 38 | 35,640,841 | 89,206,482 | 3,033,403,352 | 881,094 | none |

Lengths 3 through 66 produced 4,264,675,569 matches and 1,413,009 complete square checks. The only hit was $1071^2=1147041$. The [counts file](./a136863_overlap_counts.tsv) gives every length. The C++17 program uses Boost headers and integer arithmetic and prints each length's counts and all hits.

~~~sh
g++ -O3 -std=c++17 a136863_overlap.cpp -o a136863_overlap
./a136863_overlap --through 66
~~~

An independent Python checker computes squares directly, enumerates each integer in each high interval, and compares overlap strings. Its low, high, match, complete-check and hit counts agreed for lengths 4, 30, 36 and 40.

~~~sh
python a136863_overlap_check.py 40 24
~~~

## Equal prefix and suffix of arbitrary length

If a normalized solution $x$ begins with 1 and has equal first and last $p$ digits of value $w$, **$w$ is itself a solution**, for every $p$. The case $p=1$ is immediate. For $p\ge2$ the second digit must be zero. Otherwise the possible initial strings $11,14,17$ put the squared leading significand in $[1.21,1.39),[1.96,2.19),[2.89,3.17)$, respectively, each forcing a forbidden digit. Put $P=10^{p-1}$ and $q=\lfloor w^2/P\rfloor$, so $P\ge10$ and $w/P<1.1$. The bottom $p$ digits of $w^2$ coincide with those of $x^2$, so the units digit of $q$ is in $D$. The actual high prefix $Q=\lfloor(w+\theta)^2/P\rfloor$ is admissible, with $0\le\theta\le7/9$. The difference before flooring is at most $2(1.1)(7/9)+(7/9)^2/10<2$. Hence $0\le Q-q\le2$. Since the units digit of $q$ is at most 7, no carry occurs. All its higher digits agree with $Q$, completing the proof for $w^2$.

For any leading digit, a common $p$-digit word $w$ must have its lowest $p$ square digits admissible, and the interval from $\lfloor w^2/P\rfloor$ to $\lfloor(w+7/9)^2/P\rfloor$ must contain an admissible integer. Use the same two-ended search on $w$, replacing the final full square check by these two necessary tests. The nine-digit filter applies only for $k+9\le p$, keeping it inside the required low $p$ digits.

For $3\le p\le60$, only $w=1071,p=4$ survived. At $p=2$ the only candidates are 11 and 41, whose squares end in 21 and 81. Thus 1071 is the only possible common word for $2\le p\le60$, regardless of the length of the original integer or the intervening digits.

~~~sh
./a136863_overlap --borders-through 60
~~~
