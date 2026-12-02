"""Check the finite remainder for covers with at most four asymmetric rows."""

from collections import Counter
from math import isqrt


def prime(p):
    return p >= 2 and all(p%d for d in range(2,isqrt(p)+1))


def inspect(n):
    full = (1<<n)-1
    rows = []
    known = {}
    through = [[] for _ in range(n)]
    fixed = [[] for _ in range(n)]
    for d in range(4,(n-1)//2+1):
        for a in range(d):
            pts = range(a,n,d)
            if len(pts)<3:
                continue
            mask = sum(1<<v for v in pts)
            image = sum(1<<(n-1-v) for v in pts)
            if mask==image:
                for v in pts:
                    fixed[v].append((d,mask))
                continue
            if len(pts)>8:
                continue
            idx = len(rows)
            rows.append((d,mask,image))
            known[mask]=idx
            for v in pts:
                through[v].append(idx)

    def fill(used,moduli):
        if used==full:
            return ()
        bit=(full ^ used)&-(full ^ used)
        for d,mask in fixed[bit.bit_length()-1]:
            if d not in moduli and not mask&used:
                tail=fill(used|mask,moduli|{d})
                if tail is not None:
                    return ((d,mask),)+tail
        return None

    # A fixed noncentral row cannot cover the central half-step (even n), or
    # the point next to the center (odd n with all moduli >=4).
    first=n//2 if n%2==0 else n//2+1
    counters=Counter()

    def search(used,images,chosen):
        if chosen and used==images:
            counters['symmetric unions']+=1
            solution=fill(used,{rows[i][0] for i in chosen})
            if solution is not None:
                return tuple((rows[i][0],rows[i][1]) for i in chosen)+solution
            # Fewer than four distinct nonfixed rows cannot form a symmetric
            # union (the proof in the accompanying note is independent of fixed rows).
            assert len(chosen)==4
            return None
        missing=images & ~used
        if len(chosen)==3:
            # The last row cannot meet its own reflection. Every one of its
            # points must therefore be a missing reflected point, and conversely.
            idx=known.get(missing)
            options=() if idx is None else (idx,)
        else:
            point=first if not chosen else (missing & -missing).bit_length()-1
            options=through[point]
        for i in options:
            d,mask,other=rows[i]
            if mask&used or any(rows[j][0]==d for j in chosen):
                continue
            if len(chosen)==3 and (mask|used)!=(images|other):
                continue
            result=search(used|mask,images|other,chosen+(i,))
            if result is not None:
                return result
        return None

    return search(0,0,()), counters


if __name__=='__main__':
    totals=Counter()
    for n in range(7,358):
        bound=(n-1)//2 if n%2 else n-1
        primes=sum(prime(p) for p in range(bound//3+1,bound+1) if p%2)
        if 2*(primes-(n%2))>30:
            totals['prime-excluded lengths']+=1
            continue
        answer,counts=inspect(n)
        assert answer is None,(n,answer)
        totals['searched lengths']+=1
        totals.update(counts)
    print(dict(totals))
