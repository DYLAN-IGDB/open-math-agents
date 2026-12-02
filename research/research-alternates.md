# Two open problems under investigation

Sources checked on December 2, 2026. Each question has a concrete criterion for a solution.

## Exact interval covers with at least three hits per class

Can distinct moduli $2\le m_1<\cdots<m_r$ and residues $a_i$ partition $[1,n]\cap\mathbb Z$ into complete restricted classes each containing at least three points? A single explicit table verifying every point would answer yes. The 2006 definition requires moduli exceeding 1. [Conference question 006:13(vi)](https://westcoastnumbertheory.org/wp-content/uploads/2017/09/wcnt-problems-2006.pdf) · [Myerson's first question](https://mathoverflow.net/a/499017)

The 2009 paper treats the two-hit version. Myerson's 2026 length-344 update solves another question and uses two-hit rows. A September 2026 record reports a branch certificate and independent checks at length 108, describing earlier exclusions through 107 as preliminary; this project did not independently rerun those certificates. [Original paper](https://doi.org/10.1016/j.disc.2009.02.002) · [Length-108 record](https://zenodo.org/records/22946023)

For each length below, enumerate complete rows with $m\mid360$, $m\ge4$, and at least three hits. Branch on disjoint candidate rows through the least uncovered integer, using each modulus at most once. The exact recursion and a separate binary integer program both found no cover in this family.

| Length | Candidate rows | Recursive calls |
|---:|---:|---:|
| 108 | 243 | 591,121 |
| 120 | 267 | 518,993 |
| 144 | 306 | 2,592,137 |
| 180 | 378 | 10,790,189 |

A shortest example excludes moduli 2 and 3. If it uses 4, every odd step gives a triple with center in a fixed residue modulo 4 in the middle third. Other steps divisible by 4 cover both end runs of that orbit. A separate quadratic-moment argument on three layers shows the long steps (rows hitting at least four times) collectively involve at least two prime divisors. The weights are $g,-2g,g$ for a concave quadratic $g$; a triple contributes minus twice its squared step deviation. Long rows have limited compensation. A finite integer certificate completes the single-prime-power exclusion. Mixed primes remain open. [Interval reduction](./MPS-interval.md) · [Moment proof and certificate](./MPS-three-layers.md)

## Powers of strongly pseudoperfect integers

A positive integer $n$ is strongly pseudoperfect if some subset of its positive divisors is closed under $d\mapsto n/d$ and has sum $2n$. Wang and Zelinsky ask whether $n^k$ is strongly pseudoperfect for every such $n$ and every positive integer $k$. Their Theorem 5 handles numbers with a representation containing $1,n$. A later density paper also identifies Question 21 as open. [Question 21](https://arxiv.org/html/2609.36068v3#S4) · [Theorem 5](https://arxiv.org/html/2609.36068v3#Thmtheorem5) · [Density results](https://www.trureturing.org/research/mccormack-zelinsky-2023-question-43/)

A sufficient condition uses one paired replacement among the middle divisors of $n^2$, giving representations of every power. Together with the authors' theorem this covers all bases with at most four distinct prime factors, and all odd bases with at most twelve. The missing step is a universal construction of the required replacement or a power admitting no representation. [Construction](./StrongPowersMiddle.md) · [Three distinct primes](./StrongPowersThreePrimes.md) · [Four distinct primes](./StrongPowersFourPrimes.md) · [Odd bases](./StrongPowersOdd.md)

For $2\le n\le10^6$, a representation omitting both endpoints requires $\sigma(n)\ge3n+1$. Exactly 20,173 bases survive this filter. Subset sum over complementary orbits other than the endpoints tests the two targets $n-1$ and $2n$ (a square root contributes once). Of the survivors 17,429 reach $n-1$. Exactly 163920, 391320 and 517020 reach $2n$ without reaching $n-1$. The smallest answers McCormack and Zelinsky's separate Question 39. [2023 question](https://arxiv.org/html/2312.11661v4#Thmtheorem39) · [Independent verifier](./strong_pseudoperfect_check.py)

For $n=163920,N=n^2$, take the endpoints and the eight orbits with smaller members $2,5,8,9,16,900,3840,68300$. Their sum is $2N$. For each of the three bases, nine certificates in all give endpoint-containing representations of exponents 2, 3 and 5. Theorem 5 gives every even exponent. Theorem 12 combines endpoint-containing representations of $a,b$ into one of $a^2b$; with $a=n^2,b=n^h$ this carries $h$ to $h+4$. Starting at 3 and 5 gives all odd exponents above 1. Thus every strongly pseudoperfect base up to one million has all its positive powers strongly pseudoperfect. The general problem includes arbitrarily large bases admitting only endpoint-free representations. [Integer certificates](./strong_powers_certificates.json) · [Verification and exponent induction](./check_strong_powers.py)
