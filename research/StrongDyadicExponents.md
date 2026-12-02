# Deciding all strongly pseudoperfect exponents for a fixed odd factor

Fix a positive odd integer $m$ and define
$$
E_m=\{a\ge0:\ m2^a\text{ has a complement-closed set of positive divisors of sum }2m2^a\}.
$$
Question 38 in the original paper concerns $m=15$, for which an explicit construction is available. The follow-up asks which odd $m$ work for every sufficiently large exponent, and whether all exponents starting at a specified threshold work. [Original paper](https://arxiv.org/html/2312.11661v4#Thmtheorem38) · [Solution of Question 38 and follow-up questions](https://www.trureturing.org/research/mccormack-zelinsky-2023-question-38/)

**Theorem.** Given $m$, a finite criterion using only the positive divisors of $m$ determines the entire set $E_m$. This set is eventually periodic. The criterion decides whether $E_m$ is cofinite and, if so, finds the least exponent from which all exponents work. This gives an effective necessary and sufficient condition. A simple characterization by divisibility of the odd factor is a separate question.

## Layers of divisors

Put $B=\sigma(m)$. Every divisor of $m2^a$ has a unique expression $2^i d$ with $0\le i\le a,\ d\mid m$. Let $U_i$ be the set of odd parts selected in layer $i$ and put $s_i=\sum_{d\in U_i}d$. Closure under complementation means precisely that
$$
U_{a-i}=U_i^*,\qquad U^*=\{m/d:d\in U\}.
$$
The required sum $\sum_i 2^i s_i=2^{a+1}m$ is equivalent to the existence of integer carries satisfying
$$
c_0=0,\qquad c_i+s_i=2c_{i+1}\ (0\le i\le a),\qquad c_{a+1}=m .
$$
In the forward direction take $c_i=(\sum_{j<i}2^js_j)/2^i$. When the total is correct this is an integer, since both the target and every term still to come are divisible by $2^i$. Conversely, multiply each carry equation by $2^i$ and sum to telescope. Since $0\le s_i\le B$, induction from $c_0=0$ gives $0\le c_i\le B$.

## Reading from both ends

Choose one low and one high layer at each step. State $(p,q)$ records the left and right boundary carries of the unprocessed interval. Start at $(0,m)$. For every $U\subseteq\operatorname{Div}(m)$ put $u=\sum U,\ v=\sum U^*$ and include the directed edge
$$
(p,q)\ \longrightarrow\ \big((p+u)/2,\ 2q-v\big)
$$
precisely when its two new components are integers in $[0,B]$. The edge selects $U$ for the lower layer and $U^*$ for the upper. Conversely, each complement-closed representation determines such a path, pair by pair. Layers have distinct $2$-adic valuations, so no divisor occurs twice.

Let $S_0=\{(0,m)\}$ and take $S_{k+1}$ to be the union of all one-step successors of $S_k$. After processing $k$ pairs of layers there are two possible closing conditions.

- If $a=2k-1$, all layers are processed. Exactly the states in $S_k$ with $p=q$ can close.
- If $a=2k$, one central layer remains. A state in $S_k$ can close precisely when $2q-p\in H$, where $H=\{\sum U:U=U^*\}$. To compute $H$, take each complementary pair as a whole, counting a square root once.

When $k=0$ only the second rule applies, corresponding to $a=0$. The conditions are sufficient as well as necessary because the layers chosen at both ends combine to give a divisor set with the specified sum.

## Finiteness of the calculation

There are at most $(B+1)^2$ states, so the reachable set $S_k$ takes at most $M=2^{(B+1)^2}$ distinct values. Among $S_0,\ldots,S_M$ there must be $S_i=S_j\ (i<j)$. Successors are determined by the set, so $S_{i+t}=S_{j+t}$ for every $t\ge0$. From $k=i$ on, both closing tests repeat with period $j-i$, giving period $2(j-i)$ in the exponent. Cofiniteness means that both closing tests hold for every set in a full cycle. To test whether every exponent from $a_0$ on works, also check the finite initial segment with $a\ge a_0$. In practice the computation stops at the first repeated reachable set.

## Complete examples

| Odd factor $m$ | All admissible exponents $E_m$ |
|---:|---|
| 3 | $\{1\}$ |
| 9 | $\{2\}\cup\{a:a\ge6\}$ |
| 15 | $\{a:a\ge2\}$ |
| 21 | $\{2\}\cup\{a:a\ge4\}$ |
| 25 | Every even $a\ge8$ |
| 27 | $\{3\}\cup\{a:a\ge5\}$ |
| 33 | $\{a:a\ge5\}$ |
| 35 | Every odd $a\ge5$ |
| 39 | $\{a:a\ge2\}$ |
| 45 | $\{1\}\cup\{a:a\ge4\}$ |

Each row covers arbitrarily large exponents because it follows from exact repetition of the reachable set. Here the odd factor $m$ is fixed. The separate calculation on bases up to one million addressing general power closure varies the base and its power exponent instead.

Run `python strong_dyadic_exponents.py 3 9 15 21 25 27 33 35 39 45` to reproduce the table. The four entries of each output give the start of periodicity, the least eventual period, the accepted exponents before that point, and the accepted residue classes thereafter. The program separately generates complementary divisor pairs of the actual integers and checks all $0\le a\le8$ directly. [Standard-library verifier](./strong_dyadic_exponents.py)
