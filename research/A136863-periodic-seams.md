# Four digits at a square boundary and independently repeated words

Let $D=\{0,1,4,7\}$. Fixed-width strings are padded on the left by zeros. The problem asks when all decimal digits of $x$ and $x^2$ belong to $D$. [OEIS A136863](https://oeis.org/A136863)

## Two blocks in arbitrary order with arbitrary zero gaps

Put $A=1071,\ e\ge7$. Build $F$ from low to high starting with either 47017 or 4717447. Append any number of these two blocks in either order, optionally ending with a high block 1071. If $w$ starts at exponent $j$, the next block must start at or above $j+\operatorname{len}(2142w)$; the two lengths are 9 and 11. Then $x=A+10^eF$ always has a forbidden square digit. One block alone is allowed.

The separation means $2142F$ concatenates the words $P=100710414$ and $Q=10104771474$, with arbitrary zero gaps and an optional highest word $C=2294082$. These words are $2142$ times 47017, 4717447 and 1071, respectively. Since $1071^2=1147041<10^e$, the four square digits starting at exponent $2e$ equal

$$
 \left(F^2+\left\lfloor2142F/10^e\right\rfloor\right)\bmod10^4.
$$

The lowest block gives $F^2\bmod10^4=8289$ or 7809. Put $T=\lfloor2142F/10^e\rfloor$. Keep precisely those suffixes of $T$ of width $k$ for which $(F^2+T)\bmod10^k$ is admissible. The table allows every window from a concatenation, including zero padding above a final $P,Q$. Strings read from high to low.

| $F^2\bmod10^4$ | One digit | Two | Three | Four |
|---|---|---|---|---|
| 8289 | 1, 2, 8 | 21, 22, 82 | 821 | none |
| 7809 | 1, 2, 8 | 01, 02, 08 | 201 | none |

For each $k$, list all length-$k$ factors of $0^kY0^gX$, where $X\in\{P,Q\},Y\in\{P,Q,C\},0\le g\le k$. A window of at most four digits meets at most two words. Longer zero gaps add no factors. This padded superset has respectively 7, 20, 36 and 51 candidates. The final exclusions can also be checked by extending 821 and 201 near the highest word and adding the fourth digit.

Two consequences hold for any positive $F$. If $x=1071+10^eF,\ e\ge7$, has admissible square and $F\equiv447\pmod{1000}$, then at least one of the three digits of $2142F$ starting at exponent $e$ is forbidden. If $F\equiv47017\pmod{10^9}$, the analogous nine-digit window must contain a forbidden digit. Add the square to every admissible low truncation of $T$, retaining only admissible output. The survivor counts by width are $1,1,0$ in the first case and $1,1,3,1,4,8,20,20,0$ in the second.

## An arbitrary admissible middle and a fixed high block

Let $G\ge0$, with $G,2142G$ admissible and $2142G<10^j$. Set $F=1071\cdot10^j+G$, $x=1071+10^eF$, with $j\ge0,e\ge7$. Either congruence

$$
 F\equiv7447\pmod{10^4}\qquad\text{or}\qquad F\equiv47017\pmod{10^9}
$$

forces a forbidden digit in $x^2$.

In these cases take $(k,v)=(4,7447),(9,47017)$, respectively. The high part of $2142F$ is $C=2294082$, above an arbitrary admissible low string. With $\delta=e-j$, for $0\le i<k$ the $i$-th digit of $T$ can be any member of $D$ if $i+\delta<0$; otherwise it is $\lfloor C/10^{i+\delta}\rfloor\bmod10$. Add $v^2+T$ modulo $10^k$, rejecting forbidden digits as they appear. It suffices to check $-k\le\delta\le7$: offsets beyond these limits give an entirely admissible or entirely zero window.

For $k=4$ no offset survives. For $k=9$ only $\delta=-8$ survives. Write $T\bmod10^9=2\cdot10^8+z$, where $z$ gives the first eight fractional digits of $2142G/10^j$. Exactly 20 strings survive: one of $001,004,011,041,071$, followed by one digit of $D$, followed by 1711. Thus

$$
 \left\lfloor10^4z/2142\right\rfloor
 \le\left\lfloor10^{12}G/10^j\right\rfloor
 \le\left\lfloor10^4(z+1)/2142\right\rfloor .
$$

The middle integer is admissible because $G$ is. The 20 closed intervals contain 116 candidate integers, every one with a forbidden digit. The routine named *arbitrary_middle_certificate* checks the offsets, prefixes and integers and finishes the proof.

**A positional restriction without a specified suffix.** Under the same assumptions on $G$, assume only $10\nmid G$. If $x^2$ is admissible then $j>e$. Square column $e$ is $2G\bmod10$, so $G$ ends in 7. Thus $2142G\ge14994$ and $j\ge5$. If $e\ge j$, let $\delta=e-j$, giving $T=\lfloor C/10^\delta\rfloor$. Test the bottom five digits of $G,2142G,G^2+T$ together. For $\delta=0,1,2,3,4,5,6,\ge7$, the first empty widths are $3,5,1,1,1,3,4,1$, respectively. All these digits lie inside the bottom $j$ positions and therefore agree with the true low digits of $F^2+T$.

## A decision procedure for fixed words with independent repetition counts

Fix words $U_0,W_1,U_1,\ldots,W_m,U_m$ over $D$, with every $W_i$ nonempty, and let

$$
 x(\mathbf r)=[U_0W_1^{r_1}U_1\cdots W_m^{r_m}U_m]_{10},\qquad\mathbf r\in\mathbb N^m .
$$

The parameter set for which $x(\mathbf r)^2$ is admissible is an effectively computable finite union of linear sets. For a fixed pattern this decides existence without any bound on the repetition counts.

**Expansion.** Let $q=\operatorname{lcm}_i(10^{|W_i|}-1)$, taking $q=1$ for $m=0$. The geometric series gives $qx=\sum_i b_i10^{L_i(\mathbf r)}$, where the $b_i$ are fixed signed integers and the exponents are nonnegative integral affine expressions. Square to obtain $q^2x^2=\sum_j a_j10^{K_j(\mathbf r)}$. The possible weak orders of these exponents are described by finitely many linear equalities and inequalities.

**Carries.** At a position let $a$ be the sum of coefficients present, or zero if none. Start with carry $c=0$. As $\gcd(q,10)=1$, $q^2d\equiv c+a\pmod{10}$ determines a unique $0\le d\le9$. Reject if $d\notin D$; otherwise emit $d$ and pass to $c'=(c+a-q^2d)/10$. After the last coefficient take zero steps until the carry reaches zero or is known never to reach it. Multiplying $c+a=q^2d+10c'$ by the corresponding power of ten and summing proves that the accepted digits are exactly those of $x^2$. Induction bounds the absolute value of each surviving carry by $H=\lceil(\sum_j|a_j|+7q^2)/9\rceil$.

**Arbitrarily long empty intervals.** A zero-coefficient step is a partial deterministic map on a finite set. The step counts connecting two specified states are an effectively enumerable union of finitely many singletons and arithmetic progressions. Their periods in fact divide $\operatorname{ord}_{q^2}(10)$, taken to be 1 for $q=1$. After $t$ successful zero steps,

$$
 c_t=c_0/10^t-(q^2/10^t)\sum_{i=0}^{t-1}d_i10^i .
$$

When $10^t>9(H+1)$, integrality and $0\le d_i\le7$ imply $-q^2<c_t\le0$. This range is invariant under successful zero steps. Within it the residue modulo $q^2$ evolves by multiplication by $10^{-1}$, so within one order the process rejects or returns to the same carry. Fixing the order, equal-exponent groups and adjoining carries now imposes only linear equalities, inequalities and congruences on the parameters. Taking their finite union gives a Presburger description, effectively convertible to a semilinear representation. Existence can also be decided directly from the integer constraints.

**An independent four-parameter check.** Put $b=10^{11},G_j=(b^j-1)/(b-1)$, and take independently $e\ge7,\ h,r,s\ge0,\ U,V\in\{47017,4717447\}$. Every input

$$
 x=A+10^e(UG_r+Vb^rG_s)+A10^{e+h}b^{r+s}
$$

is excluded. The four-digit test covers $r+s>0$. If $r=s=0$ its square has middle block 2294082 isolated by $e+h\ge7$. Write $e=11X+u,\ h=11Y+v$, splitting into 121 classes for $u,v\in[0,10]$. Enumerate the exponent orders and coincident groups in the square of

$$
 (b-1)x=A(b-1)-U10^ub^X+(U-V)10^ub^{X+r}
           +V10^ub^{X+r+s}+A(b-1)10^{u+v}b^{X+Y+r+s}.
$$

Since $(b-1)^2\equiv1\pmod b$, a carry step extracts 11 decimal digits. The program uses exact Fourier–Motzkin elimination only to reject empty rational relaxations. A relaxation may retain extra integer-infeasible branches, but even the relaxed terminal count is zero. The program checks explicitly that all reachable empty-step cycles here have period 1.

| $U$ | $V$ | Recursive nodes | Digit-valid transitions | Accepted |
|---|---|---:|---:|---:|
| 47017 | 47017 | 1461 | 1340 | 0 |
| 47017 | 4717447 | 2806 | 2685 | 0 |
| 4717447 | 47017 | 2800 | 2679 | 0 |
| 4717447 | 4717447 | 1501 | 1380 | 0 |

Run the [verification program](./a136863_periodic_seams.py) with Python. The parameters can have arbitrarily many digits. The general algorithm treats each fixed pattern; no finite list of patterns covering all candidates has been established.
