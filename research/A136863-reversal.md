# Decimal reversal and the palindrome case of A136863

Call a nonnegative integer a solution if it and its square use only $S=\{0,1,4,7\}$. For a positive integer $x$ without trailing zeros let $R(x)$ reverse its decimal digits.

**Theorem.** If $x>1$ is a solution with nonzero units digit, then $R(x)^2$ contains a digit outside $S$. Consequently the only nonnegative decimal palindromes that are solutions are 0 and 1. The proof allows arbitrary length and support and uses no computer search. It settles the palindrome case of Robert Israel's conjecture. [Original conjecture](https://oeis.org/A136863)

## The low square digits leave four possibilities

Write $x$ from right to left as $d_0,d_1,\ldots,d_h$, setting $d_j=0$ for $j>h$. We must have $d_0=1$, since the squares of 4 and 7 end in 6 and 9. At the smallest other nonzero exponent $a>0$, the square digit is $2d_a\bmod10$, forcing $d_a=7$.

If $a=1$, the reversal begins with 17. Its leading significand lies in $[1.7,1.8)$, whose square has integer part 2 or 3. Now assume $a\ge2$. Put $x=1+w$; since $10^{2a}\mid w^2$, columns 1 to $2a-1$ of the square come entirely from $2w$. The incoming carry is 0 or 1.

- With carry 0, the only possible inputs are 0 and 7, and 7 produces carry 1.
- With carry 1, the possible totals $1+2d$ for $d=0,1,4,7$ are $1,3,9,15$. Only $d=0$ works, resetting the carry to zero.

Hence $d_{a+1}=0$, and the nonzero digits from 1 through $2a-1$ are isolated 7s. Set $E=d_{2a-1}$, $D=d_{2a}$. Column $2a$ receives the first contribution of $w^2$, namely 49, so the total is $49+2D+\mathbf1_{E=7}$. Requiring an allowed units digit leaves $(E,D)=(0,1),(0,4),(7,0),(7,7)$. If $E=7$, then also $d_{2a-2}=0$.

## All four cases fail at the high end of the reversal

Write $z=R(x)/10^h=1+10^{-a}t$, whose $j$-th fractional digit equals $d_j$. From $d_a=7,\ d_{a+1}=0$ and the bound 7 on all later digits,

$$
 7\le t\le7+7/90.
$$

Let $M=\lfloor10^{2a}(z-1)\rfloor$ and $f=10^{2a}(z-1)-M$. Since $0\le f\le7/9$ and $(7+7/90)^2+14/9<52$,

$$
 K=\lfloor t^2+2f\rfloor\in\{49,50,51\},\qquad
 Q=\lfloor10^{2a}z^2\rfloor=10^{2a}+2M+K.
$$

The last two digits of $M$ are $E,D$. Thus:

| $E$ | $D$ | Forbidden digit in $Q$ |
|---:|---:|---|
| 0 | 1 | Last two digits 51–53, tens digit 5. |
| 0 | 4 | Last two digits 57–59, tens digit 5. |
| 7 | 0 | Last two digits 89–91, tens digit 8 or 9. |
| 7 | 7 | $d_{2a-2}=0$, so $M$ ends in 077. The last three digits of $Q$ are 203–205, hundreds digit 2. |

As $a\le h$, $Q$ is $R(x)^2$ with its last $2(h-a)$ digits removed. The forbidden digit therefore belongs to the actual square. A positive palindrome has nonzero last digit and equals its reversal, ruling out all $x>1$. Both 0 and 1 work.

The proof also excludes partial symmetry at the ends. Given such a solution with first nonzero positive exponent $a\ge2$, any integer over $S$ whose first $2a+1$ digits are $d_0,d_1,\ldots,d_{2a}$ has a forbidden square digit. The rest of that integer is arbitrary, since only upper bounds on $t,f$ use it. The general conjecture remains open; publication priority for this subcase has not been established here.

## Lean verification

Lean 4.33.1 checked the reversal theorem and the classification including 0. The formal reversal relation requires two integers of the same length $h+1$ with equal corresponding reversed digits. A palindrome satisfies this relation with itself. The main theorems are **A136863.reversal_exclusion** and **A136863.palindrome_classification**. [Main proof](A136863Reversal.lean) · [Reversal relation and digits](A136863ReversalDigits.lean) · [Low digits](A136863ReversalLow.lean) · [Prefix lemma](A136863ReversalPrefix.lean) · [High digits](A136863ReversalHigh.lean) · [Digit definitions](A136863Gap.lean)

Rebuild the six modules from this directory using Bash and elan. They use only Lean's standard library. The reported axiom dependencies for both theorems are *propext*, *Classical.choice* and *Quot.sound*.

~~~sh
(
  set -eu
  export LEAN_PATH=$(mktemp -d)
  for m in A136863Gap A136863ReversalLow A136863ReversalHigh A136863ReversalDigits A136863ReversalPrefix A136863Reversal; do
    lean +leanprover/lean4:v4.33.1 -o "$LEAN_PATH/$m.olean" "$m.lean"
  done
  printf '%s\n' 'import A136863Reversal' '#print axioms A136863.reversal_exclusion' '#print axioms A136863.palindrome_classification' > "$LEAN_PATH/Audit.lean"
  lean +leanprover/lean4:v4.33.1 "$LEAN_PATH/Audit.lean"
)
~~~
