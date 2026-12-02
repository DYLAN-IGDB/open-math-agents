# The three-hit interval-cover question of Myerson, Poon and Simpson

Does some integer interval $[1,n]$ admit an exact cover by complete restricted residue classes of distinct moduli $1<m_1<\cdots<m_t$, each containing at least three points? One must include every interval point in a chosen residue. The original paper uses at least two hits. Conference question 006:13(vi) specifies distinct moduli greater than 1 and asks about at least $k$ hits; Myerson later singled out $k=3$. The 2026 length-344 example answers the separate question about moduli divisible by 4 and permits two hits. Emanuel's 2011 thesis, chapter 4, printed p. 51 (PDF p. 61), reports exhaustion through $n=105$ and a general row-count bound. The conference statement, published abstract, author's restatement and thesis were consulted; the seven-page publisher text was unavailable for that check. [2009 paper](https://doi.org/10.1016/j.disc.2009.02.002) · [Conference problem](https://westcoastnumbertheory.org/wp-content/uploads/2017/09/wcnt-problems-2006.pdf#page=4) · [Myerson's update](https://mathoverflow.net/a/499017) · [Emanuel's thesis](https://doi.org/10.25949/19441907)

## Reduction of a shortest example

If all moduli share $g>1$, restrict to a residue modulo $g$ and rescale by translation and division by $g$. Every surviving row retains all its hits and the reduced moduli are distinct. If there is an original modulus $g$, avoid its one residue to keep reduced steps greater than 1. All orbits are nonempty since every original step is at most $(n-1)/2$. This gives a shorter cover. Thus the moduli of a shortest example are relatively prime as a set. If a modulus $p=2$ or 3 occurs, every step coprime to it traverses all residues modulo $p$ within its first $p$ hits. This would intersect the row of modulus $p$, so all steps are divisible by $p$, already excluded. A shortest example has minimum modulus at least 4.

## A row of modulus 4

Let this row occupy residue $a$. In a shortest example there is an odd modulus. Each odd step $d$ has exactly three hits $b-d,b,b+d$, since four would traverse all residues. The skipped residue is $b+2d\equiv b+2\bmod4$, so $b\equiv a+2$ and the ends lie on $a\pm1$. Completeness gives $b-2d\le0,b+2d\ge n+1$, hence $\lceil n/3\rceil+1\le b\le\lfloor2n/3\rfloor$ and $n/4<d\le(n-1)/2$. There are at most $\lceil n/12\rceil$ odd moduli. A step 2 modulo 4 must alternate between $a\pm1$. Thus on $a+2$ every noncenter point belongs to a step divisible by 4. Evaluating $\sum_x z^{x-a}$ at $z=i$ and taking real parts gives, after the $a$-orbit terms cancel, $N=o+\sum_j k_j$ on $a+2$, where $o$ is the number of odd moduli, $N$ its size and $k_j$ the hit counts of its rows of steps divisible by 4. This recovers the orbit count; the additional restriction is the location of all centers in the middle third.

Rescale orbit $a+2$ by 4. Its $s$ surviving rows have distinct steps at least 2 and omit exactly the odd-row centers, so cover at least $\lfloor n/12\rfloor$ successive points at each end. A union of $s$ residue classes that misses any integer cannot cover $2^s$ consecutive integers. Indeed $\prod_j(\exp(2\pi i(t-b_j)/q_j)-1)$ vanishes exactly on their union. It is a sum of at most $2^s$ exponentials with distinct nonzero bases after collecting terms. A run of zeros of that length would force identical vanishing by Vandermonde invertibility. There is at least one center, so $s\ge\lceil\log_2(\lfloor n/12\rfloor+1)\rceil$. This counts only the additional rows on $a+2$, excluding the original modulus 4.

## Finite check for the modulus-4 branch

For $106\le n\le250$ there is no cover that contains modulus 4 and excludes 2 and 3. Enumerate each entire residue for $4\le d\le(n-1)/2$, discarding those with fewer than three hits. Start with each residue modulo 4, select a row through an uncovered point, and remove all rows intersecting it or using its modulus. This branches on every possible completion. The runs for $n=248,249,250$ visited 164057, 206549 and 220100 nodes. These counts concern only the modulus-4 branch. Here points are numbered from 0 by translation.


```python
from time import perf_counter
def solve(n,force4=False):
 full=(1<<n)-1
 by=[0]*n
 mods={}
 masks=[]
 rows=[]
 for d in range(4,(n-1)//2+1):
  for a in range(d):
   pts=range(a,n,d)
   if len(pts)<3:continue
   r=len(rows);bit=1<<r;mask=sum(1<<j for j in pts)
   masks.append(mask);rows.append((a,d))
   mods[d]=mods.get(d,0)|bit
   for j in pts:by[j]|=bit
 conf=[]
 for a,d in rows:
  cl=mods[d]
  for j in range(a,n,d):cl|=by[j]
  conf.append(cl)
 allrows=(1<<len(rows))-1
 nodes=0
 def dfs(todo,avail):
  nonlocal nodes
  nodes+=1
  if not todo:return ()
  rem=todo;best=0;k=len(rows)
  while rem:
   bit=rem&-rem;rem-=bit
   cand=avail&by[bit.bit_length()-1];m=cand.bit_count()
   if m==0:return None
   if m<k:
    k=m;best=cand
    if m==1:break
  while best:
   bit=best&-best;best-=bit;i=bit.bit_length()-1
   hit=dfs(todo^masks[i],avail&~conf[i])
   if hit is not None:return (rows[i],)+hit
  return None
 if not force4:
  hit=dfs(full,allrows);return nodes,hit
 for i,(a,d) in enumerate(rows):
  if d!=4:continue
  hit=dfs(full^masks[i],allrows&~conf[i])
  if hit is not None:return nodes,(rows[i],)+hit
 return nodes,None

for n in range(106,251):
    nodes, answer = solve(n, True)
    assert answer is None, (n,answer)
    if n >= 248:
        print(n,nodes)
```

The restrictions on odd triples and on the rows covering both end intervals still allow unresolved lengths and other minimum moduli.
