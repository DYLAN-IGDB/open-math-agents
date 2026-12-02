# How the first collision forces another in A136863

Let $D=\{0,1,4,7\}$, with $x,x^2$ admissible and $x$ normalized to end in 1. Index positions from zero, write $d_j$ for an input digit, and let $A$ be the support. A relation $i+j=k$ among positive positions, with $i=j$ allowed, gives two representations of column $k$: $(i,j),(0,k)$. We study what follows the [first collision](./A136863-Sidon.md).

**Two-collision theorem.** Call a column a collision if it has at least two unordered representations as $i+j$ for $i,j\in A$. Every normalized solution other than 1 and 1071 has distinct first and second collision columns $r<r'$, with
$$
 r<r'\le2r+2.
$$
This classifies inputs with at most one collision column, regardless of its multiplicity, support size or length. The second collision may involve two positive pairs and need not use the units.

## When the first two positive positions are $a,2a$

Let $a\ge2$ be the first positive nonzero position, with no nonzero position in $(a,2a)$. Then
$$
 d_a=7,\quad d_{2a}\in\{1,4\},\quad d_{2a+1}=1,\quad \{3a,3a+1\}\cap A\ne\varnothing .
$$
Thus $a+a=2a$ is followed by $a+2a=3a$ or $a+(2a+1)=3a+1$, without assumptions on higher digits.

The square digit $2d_a\bmod10$ forces 7. The carry into $2a$ is zero, since $a\ge2$ and the interval is empty. The only allowed units of $49+2d_{2a}$ occur for totals 51 or 57. The next column $5+2d_{2a+1}$ forces input 1, output 7, carry zero. From $2a+2$ through $3a-1$, only $2d_j$ contributes, so the carry into $3a$ is 0 or 1. If $d_{3a}=d_{3a+1}=0$, raw column $3a$ is $14d_{2a}=14$ or 56. If admissible, it sends 1 or 5, respectively. Column $3a+1$ then has the unique positive pair $(a,2a+1)$ of weight 14 and total 15 or 19. Both fail.

## First collision at $2a$ with other nonzero digits below it

Again $a\ge2$. Let $b$ be the next nonzero position after $a$, with $b<2a$. The first-collision calculation gives $b\ge a+2,\ d_b=7$. Then $d_{a+b}\ne0$, forcing another relation, except possibly when all three conditions
$$
 b=a+2,\qquad d_{2a-1}=d_{2a}=d_{2a+1}=7
$$
hold together.

The next positive-pair sum after $2a$ is $a+b$, represented uniquely by $(a,b)$ among positive pairs. If $d_{a+b}=0$, its raw coefficient is 98. Earlier columns other than $2a$ contain at most a contribution from the units and a new digit. The incoming carry at $2a$ is 0 or 1, with 1 occurring exactly for $d_{2a-1}=7$. Since $d_{2a}\ne0$, the only admissible totals are 51, 57, 64, the last requiring $d_{2a-1}=d_{2a}=7$.

At $2a+1$ incoming 5 allows only input 1 and sends zero. Incoming 6 allows input 4 or 7 and sends 1 or 2. Thus the carry into $2a+2$ is at most 2, attaining 2 only after the three sevens above. If this precedes $a+b$, processing $2d_{2a+2}$ reduces the carry to at most 1, and it stays so until $a+b$. Neither 98 nor 99 is admissible. Thus only the stated exception can avoid $d_{a+b}\ne0$.

## The branch with first collision $3a-1$

For $a\ge4$, the first-collision theorem gives $b=2a-1,\ d_b=7,\ d_{2a}=0,\ d_{2a+1}=1$, with total 100, 101 or 107 at $3a-1$. A further relation $a+(2a+1)=3a+1$ is forced. Indeed column $3a$ receives 10 and has no positive pair; its total $10+2d_{3a}$, when admissible, sends 1 or 2. At $3a+1$ the sole positive pair is $(a,2a+1)$, since $2b=4a-2>3a+1$. Its contribution 14 plus either carry is forbidden, forcing $d_{3a+1}\ne0$.

## Repeated distance-three encounters above a low 1071

If $x>1071$ ends in 1071, let $e$ be the first higher nonzero position. The first-collision classification gives $e\ge7,\ d_e=7,\ d_{e+1}\in\{1,4\}$. Among **any four successive nonzero positions in $[e,2e-1]$**, some $j$ has $d_{j-3}\ne0$. Since position 3 is occupied, this gives $3+(j-3)=j$.

Write $x=1071+10^e w$. Since $1071^2=1147041<10^e$, the square digits in the window are the lowest $e$ digits of $2142w$, independent of higher inputs. Read $w$ from below. A state $(c,m)$ records the carry and the occupancy of the last three inputs, most recent in the lowest bit. Start at $(0,0)$. Accept digit $d\in D$ only if $(c+2142d)\bmod10\in D$, and move to
$$
 \left(\lfloor(c+2142d)/10\rfloor,\ (2m+[d\ne0])\bmod8\right).
$$
There are 141 reachable states. Delete edges where the new digit is nonzero and the top bit of $m$ is set, so surviving reads have no new distance-three encounter. Remove the zero-input loop at the all-zero state, which reads no nonzero digits. The resulting directed graph is acyclic with longest path nine. The counts of starting states from which at most 0, 1, 2, 3 nonzero digits can be read are respectively 104, 23, 7, 7, grouped by their exact maximum. Thus an encounter occurs by the fourth nonzero digit, even starting partway through the window. The following complete standard-library calculation is independent of $e$.

~~~python
from collections import Counter
from graphlib import TopologicalSorter

graph = {}
todo = [(0, 0)]
while todo:
    state = todo.pop()
    if state in graph:
        continue
    carry, mask = state
    graph[state] = []
    for digit in (0, 1, 4, 7):
        carry_out, output = divmod(carry + 2142 * digit, 10)
        if output not in (0, 1, 4, 7):
            continue
        target = carry_out, (2 * mask + (digit != 0)) % 8
        graph[state].append((digit, target))
        todo.append(target)

assert len(graph) == 141
safe = {
    state: [(digit, target) for digit, target in edges
            if not (digit and state[1] & 4)
            and (state, digit, target) != ((0, 0), 0, (0, 0))]
    for state, edges in graph.items()
}
order = TopologicalSorter({
    state: [target for digit, target in edges] for state, edges in safe.items()
})
step_count, nonzero_count = {}, {}
for state in order.static_order():
    step_count[state] = max((1 + step_count[t] for _, t in safe[state]), default=0)
    nonzero_count[state] = max(((d != 0) + nonzero_count[t] for d, t in safe[state]), default=0)
assert max(step_count.values()) == 9
assert Counter(nonzero_count.values()) == {0: 104, 1: 23, 2: 7, 3: 7}
~~~

Two distinct kinds of relation are already forced near the start. Once the initial adjacent $e,e+1$ have been read, forbid further adjacent nonzero digits. The complete lists of prefixes, written from low to high, are:

| Length | Input prefixes |
|---:|---|
| 2 | 71, 74 |
| 3 | 710 |
| 4 | 7104, 7107 |
| 5 | 71040 |
| 6 | 710404, 710407 |
| 7 | None |

If instead one forbids distance three, the lists at lengths 2 through 5 are $\{71,74\},\{710,744,747\},\{7440,7470\},\{74700\}$; at length 6 the list is empty. Both tests use the same integer transitions. Since $e\ge7$, the window reaches $e+6$. Besides $1+e=e+1$, there is another relation with summand 1 and a relation with summand 3. Even if their right sides coincide, the unordered pairs differ.

## Uniform bound on the second collision

In every branch of the first-collision classification we exhibit a collision in $(r,2r+2]$.

**Case $a=1$.** If $d_2=7$, column $r=2$ has total 64. If $d_3\ne0$, 3 has two representations. Otherwise column 3 totals $2\cdot7^2+6=104$; $d_4=0$ would give the forbidden $49+10=59$ at 4. Thus either 3 or 4 is a second collision. The remaining branch extends 1071 and has $r=e+1$. The short prefix tables give $r<r'\le e+6\le2r+2$.

**Case $a\ge2,\ r=2a$.** If $(a,2a)$ contains no nonzero position, the first lemma gives a collision at $3a$ or $3a+1$. Otherwise the next lemma gives $a+b$ except when $2a-1,2a,2a+1$ are all occupied. In that event $(2a-1)+(2a+1)=2a+2a$ collides at $4a$. Each column is in the required interval.

**Case $a\ge2,\ r=a+b>2a$.** Here $a+2\le b\le2a-1$, with $2a-1,2a+1\in A$ and $2a\notin A$. If $b=2a-1,\ a\ge4$, the preceding lemma gives $3a+1$. For $a=3,b=5$, positions $3,5,7$ give $3+7=5+5$. This branch does not arise for $a=2$.

For $b<2a-1$, let $c$ be the next nonzero after $b$. Then $c\le2a-1$ and $d_a=d_b=d_c=7$. If $b-a=2$ or $c-b=2$, take the corresponding pair $u,u+2$ with $u\in\{a,b\}$ and $u<2a-1$. Now
$$
 u+(2a+1)=(u+2)+(2a-1)
$$
is a distinct higher collision, at most $2r+2$. Otherwise $b-a,c-b\ge3$, and the next positive-pair sum $t=\min(2b,a+c)$ satisfies $t\ge r+3$.

Column $r$ sends 10. At $r+1$ only the units pair can contribute, allowing input 0 or 7. A 7 sends 2 to $r+2<t$, where $2+2d_{r+2}$ forces a nonzero input. The three consecutive positions $r,r+1,r+2$ yield a collision at $2r+2$.

If $d_{r+1}=0$, it sends 1, forcing $d_{r+2}=0$ and zero outgoing carry. Before $t$ the only terms are $2d_j$, so $t$ receives 0 or 1. If $2b=a+c$, then $t$ itself collides. If $a+c<2b$, its positive-pair contribution 98 cannot work with either carry, forcing $d_t\ne0$ and another representation.

It remains that $t=2b<a+c$ and $(b,b)$ is its sole pair. Its 49 needs an incoming 1, possible only with $d_{t-1}=7$, since raw column $t-1$ has just $2d_{t-1}$. The diagonal sends 5. If $a+c=t+1$, its unique positive pair contributes 98, which fails with 5 and forces $d_{t+1}\ne0$, a collision. If $a+c>t+1$, then $5+2d_{t+1}$ forces input 1. Hence $2b-1,2b+1$ are occupied, giving
$$
 (2b-1)+(2a+1)=(2b+1)+(2a-1)=2r
$$
with distinct pairs. Both $t,t+1$ are at most $2r+2$. This completes the proof.

The multiplier window ends at $2e-1$, because the new term $10^{2e}w^2$ then enters. For example, for any finite set $J$ of nonnegative integers containing 0, let
$$
 w=47017\sum_{j\in J}10^{9j},\quad e\ge9(\max J+1),\quad x=1071+10^e w .
$$
Since $2142\cdot47017=100710414$, nine-digit blocks do not overlap in either $w$ or $2142w$, and $2142w<10^e$. The bottom $2e$ square digits are admissible, but digit $2e$ is precisely the first forbidden digit, 9, from the units of $w^2$. This gives arbitrarily many nonzero inputs and arbitrarily long admissible low and middle portions. Its leading prefix 47 also fails at the high end. Support collisions and the complete low multiplier states alone do not solve the [original problem](https://oeis.org/A136863).
