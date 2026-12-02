# Myerson–Poon–Simpson 的三点区间覆盖

## 原题与已知计算

设整数区间为 `[1,n]`，模数满足 `1<m₁<⋯<mₜ`。每一行选一个完整的同余类在区间内的全部点。各行不重叠且并为区间，每行至少含三个点。问题是是否存在这样的 n。完整类的要求很重要：不能从一条较长的等差数列中任取三个点，模数 1 也被排除。

2009 年 Myerson、Poon 与 Simpson 的论文以每类至少两点定义 IRDCS。两位作者在 2006 年会议问题 006:13(vi) 已明确写出严格大于 1 的互异模数及至少 k 点的问题。Myerson 后来把 k=3 单列为第一问。2026 年公开的 344 点例子回答的是「一切模数都可被 4 整除」且只要求两点的第三问。Emanuel 2011 年博士论文第 4 章（正文第 51 页，PDF 第 61 页）报告完整排除了 n≤105 的三点问题，还给出一般的类数上界。当前核验使用 2009 年出版摘要、原作者的会议题面及重述、博士论文全文；出版社七页正文未直接取到。[2009 年论文](https://doi.org/10.1016/j.disc.2009.02.002) · [2006 年会议题](https://westcoastnumbertheory.org/wp-content/uploads/2017/09/wcnt-problems-2006.pdf#page=4) · [Myerson 重述及更新](https://mathoverflow.net/a/499017) · [Emanuel 论文](https://doi.org/10.25949/19441907)

## 最短例子的约化

若所有模数有公共因子 g>1，限制到一个固定的模 g 余数轨道并平移除以 g。所有与该轨道相交的类都完整落在其中，原有至少三个点全部保留，且模数除以 g 后仍互异。若原系统含有步长 g，避开它所占的唯一轨道即可确保新模数均超过 1；所有轨道都非空，因为原系统的步长至多 `(n−1)/2`。得到更短的例子。因此最短例子的所有模数的最大公因数等于 1。

若含模数 p=2 或 3，任何与 p 互素的其他步长，在连续至少 p 个本类点中遍历所有模 p 剩余类，与原类冲突。因此每个模数都被 p 整除，可按上段约化。故最短例子的最小模数至少为 4。

## 模数 4 的特殊结构

设模数 4 出现，所占轨道为 a（模 4）。若是最短例子，至少有一个奇模数，因为不可能所有模数均为偶数。

1. 每个奇模数 d 恰好命中三个点，否则连续四次命中将遍历模 4 的四条轨道。设三个点为 `b−d,b,b+d`，则 b 在 `a+2` 轨道，首尾分别在 `a+1,a+3` 轨道。这是因为唯一跳过的模 4 剩余类为 `b+2d≡b+2`。完整截取还给出 `b−2d≤0`、`b+2d≥n+1`，结合 `1≤b−d,b+d≤n` 得
   `ceil(n/3)+1 ≤ b ≤ floor(2n/3)`，同时 `n/4<d≤(n−1)/2`。所以奇模数的个数不超过 `ceil(n/12)`。
2. 步长 `2 mod 4` 的类只能在 `a±1` 两条轨道间交替，否则与 a 轨道相撞。因此 `a+2` 轨道中，所有不属于上述中心 b 的点，都属于某个步长为 4 的倍数的类。
3. 把生成多项式 `Σₓ z^(x−a)` 在 z=i 处求值并取实部。每个奇模数三点类贡献 −1；步长 `2 mod 4` 的类贡献 0；`a+2` 轨道的 4 倍数类贡献其命中数的负值。设该轨道共有 N 点，且其中有 s 个 4 倍数类，长度为 `k₁,…,kₛ`，奇模数个数为 o，就有 `N=o+Σkⱼ`。实部本身等价于数这一条轨道，并未单独产生矛盾。更多信息来自中心位置被限制在中间三分之一。

把 `a+2` 轨道平移并除以 4，留下一个连续整数区间。上述 s 个类的缩小步长均至少为 2，互不相同。它们联合覆盖该区间的两端，未覆盖点恰是奇类的中心。每一端至少有 `floor(n/12)` 个连续的已覆盖位置，因为原区间首尾各有至少 `floor(n/3)` 个位置不含中心。

若若干同余类 `bⱼ (mod qⱼ)` 漏过某整数，则它们不能联合覆盖 `2^s` 个连续整数。构造
`F(t)=∏ⱼ (exp(2πi(t−bⱼ)/qⱼ)−1)`。它正好在已覆盖位置为零；展开、合并相同频率后是至多 `2^s` 项不同非零底数的指数和。连续取零达到项数即由范德蒙德行列式非零推出处处为零，与漏点矛盾。最短例子确有奇类，故有漏点，遂得

```
s ≥ ceil(log₂(floor(n/12)+1)).
```

此处 s 只计落在指定一条轨道上的其他 4 倍数类，另须加上最初的模数 4 本身。

## 模数 4 的有限检验

完整枚举了 `106≤n≤250`，要求含有模数 4，且不使用 2、3。所有长度都没有解。算法枚举 `4≤d≤(n−1)/2` 的每个余数，并一次取出其全部区间点；点数小于三的行直接剔除。按模数 4 的四种余数分别开始，在任一尚未覆盖点选一行，删除与之相交或同模数的行，再递归。任一完整解必在这些互不遗漏的分支中。计算在 n=248、249、250 分别访问 164057、206549、220100 个节点。这一结果只排除了最小模数为 4 的分支，不能把一般发现界写成 n>250。

下列 Python 代码可独立运行。点在程序内以 `0,…,n−1` 编号，整体平移不改变存在性。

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

含模数 4 的最短候选必须具有上述奇三点类和穿过两端的 4 倍数类。这些条件共同不足以排除任意 n。其余最小模数也仍未解决。
