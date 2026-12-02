# Counterexamples to uniqueness claims about pseudoperfect numbers

McCormack and Zelinsky's Conjecture 46 says that 6 is the only positive integer that is both primary pseudoperfect and strongly pseudoperfect. Conjecture 47 weakens the first condition to weak primary pseudoperfection. **The least counterexample to both conjectures is $47058$.** The same paper conjectures that no Giuga number is strongly pseudoperfect. **The least counterexample is $66198$.** This last assertion appears without a number immediately after Conjecture 47. The Agoh–Giuga conjecture on Bernoulli numbers is a different question. [Conjectures 46 and 47 and the following paragraph](https://arxiv.org/html/2312.11661v4#Thmtheorem46)

## Two short certificates

In the table, $P$ is the full set of prime factors and $A$ lists the smaller members of the **retained** complementary pairs. Every $d\in A$ divides $n$ and is less than $\sqrt n$. Thus $\{d,n/d:d\in A\}$ consists of exactly 16 distinct divisors and is closed under complementation.

| $n$ | $P$ | $\sum_{p\mid n} n/p$ | $A$ | $\sum_{d\in A}(d+n/d)$ |
|---:|---|---:|---|---:|
| 47058 | 2, 3, 11, 23, 31 | 47057 | 1, 2, 3, 22, 23, 31, 33, 93 | 94116 |
| 66198 | 2, 3, 11, 17, 59 | 66199 | 1, 2, 3, 11, 33, 51, 66, 187 | 132396 |

In both rows $n=\prod_{p\in P}p$, and the last column equals $2n$. Hence both numbers are strongly pseudoperfect. The third column in the first row is $n-1$, giving $1/n+\sum_{p\mid n}1/p=1$ and thus both primary and weak primary pseudoperfection. In the second row it is $n+1$, giving $\sum_{p\mid n}1/p-1/n=1$ and hence a Giuga number. These certificates verify strong pseudoperfection for a known primary pseudoperfect number and a known Giuga number. Priority is unestablished. [Butske, Jaje and Mayernik's primary pseudoperfect numbers](https://www.ams.org/journals/mcom/2000-69-229/S0025-5718-99-01088-1/) · [Borwein and coauthors' Giuga numbers](https://www.cecm.sfu.ca/~pborwein/PAPERS/P114.pdf#page=9)

To verify minimality, initialize zero for each $n\le66198$ and add $n/p$ for each prime divisor $p$ to obtain $T(n)$. From 2 through 47058, the only integers satisfying $n\mid T(n)+1$ are $2,6,42,1806,47058$. From 2 through 66198, the only composite integers satisfying $n\mid T(n)-1$ are $30,858,1722,66198$. Starting at zero, enumerate the attainable sums of deleted complementary orbits. In the first list only 6 and 47058 allow a remaining sum of $2n$, and in the second list only 66198 does. Even the full divisor sum of $n=1$ is less than 2. The standard-library program reproduces these checks. [Verifier](./mccormack_zelinsky_examples.py)

Two larger independent counterexamples follow. Let $\sigma(n)$ denote the sum of all positive divisors. Take distinct divisors $L$, all satisfying $d<\sqrt n$. Deleting each pair $\{d,n/d\}$ leaves a complement-closed set. If
$$
\sum_{d\in L}(d+n/d)=\sigma(n)-2n,
$$
then the remaining sum is $2n$, proving that $n$ is strongly pseudoperfect. Both deletions below retain 1 and $n$.

## A common counterexample to Conjectures 46 and 47

Let
$$
n=52\,495\,396\,602=2\cdot3\cdot11\cdot17\cdot101\cdot149\cdot3109.
$$
Its displayed factors are distinct primes. In the same order, the quotients $n/p$ are
$$
26\,247\,698\,301,\ 17\,498\,465\,534,\ 4\,772\,308\,782,\
3\,087\,964\,506,\ 519\,756\,402,\ 352\,318\,098,\ 16\,884\,978 .
$$
Their sum is $n-1$. Dividing by $n$ gives $1/n+\sum_{p\mid n}1/p=1$, so $n$ is both primary pseudoperfect and weak primary pseudoperfect. Butske, Jaje and Mayernik previously listed it as primary pseudoperfect. [Table of primary pseudoperfect numbers](https://www.ams.org/journals/mcom/2000-69-229/S0025-5718-99-01088-1/)

For strong pseudoperfection, delete the ten pairs indexed by the following smaller members.

~~~text
3, 101, 187, 1717, 6666, 15049, 30098, 105706, 113322, 165539
~~~

Adding the ten divisors and their complements gives a deleted sum of $18\,344\,342\,796$. On the other hand, the squarefree factorization gives
$$
\sigma(n)=3\cdot4\cdot12\cdot18\cdot102\cdot150\cdot3110
          =123\,335\,136\,000.
$$
The remaining $128-20=108$ divisors have sum
$$
123\,335\,136\,000-18\,344\,342\,796=104\,990\,793\,204=2n .
$$
This proves the two properties for an integer different from 6.

## The unnumbered assertion about Giuga numbers

Let
$$
N=432\,749\,205\,173\,838=2\cdot3\cdot7\cdot59\cdot163\cdot1381\cdot775807.
$$
This is a known Giuga number. Direct addition gives $\sum_{p\mid N}N/p=N+1$, equivalently $\sum_{p\mid N}1/p-1/N=1$. [Factorization given by Borwein and coauthors](https://www.cecm.sfu.ca/~pborwein/PAPERS/P114.pdf#page=9)

The following fourteen smaller divisors specify a strongly pseudoperfect representation by deletion.

~~~text
6, 7, 59, 163, 326, 354, 826, 2282, 9617, 9667, 19234, 450206,
775807, 13281077
~~~

The prime factorization gives $\sigma(N)=1\,012\,811\,509\,923\,840$. The fourteen deleted pairs sum to $147\,313\,099\,576\,164$. The remaining $128-28=100$ divisors have sum
$$
1\,012\,811\,509\,923\,840-147\,313\,099\,576\,164
=865\,498\,410\,347\,676=2N .
$$

Each table is a complete certificate. Checking it requires no subset search. The accompanying program verifies the prime factors by trial division, generates every positive divisor, checks distinctness of the deleted entries and closure of the complement, and independently sums the retained entries. [Standard-library verifier](./mccormack_zelinsky_examples.py)
