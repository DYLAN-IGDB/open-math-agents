"""Small independent audit using exact Python squares and decimal string joins."""

import re
import sys
from collections import defaultdict


D = "0147"
bad = re.compile("[235689]")


def solve(n, k):
    low = ["1"]
    high = ["1", "4"]
    for i in range(1, k):
        p = 10 ** i
        low = [s for suffix in low for d in D for s in [d + suffix]
               if str(int(s) ** 2 // p % 10) in D]
        children = []
        for head in high:
            for d in D:
                s = head + d
                x = int(s)
                lower = x ** 2 // p
                upper = (9 * x + 7) ** 2 // (81 * p)
                if any(not bad.search(str(w)) for w in range(lower, upper + 1)):
                    children.append(s)
        high = children
    overlap = 2 * k - n
    bins = defaultdict(list)
    for s in low:
        bins[s[:overlap]].append(s)
    joined = 0
    passed = 0
    hits = []
    for head in high:
        for tail in bins[head[-overlap:]]:
            joined += 1
            x = int(head + tail[overlap:])
            square = x ** 2
            if min(k, n-k) >= 9 and bad.search(str(square // 10 ** k % 10 ** 9)):
                continue
            passed += 1
            if not bad.search(str(square)):
                hits.append(x)
    print(f"length={n} k={k} low={len(low)} high={len(high)} joined={joined}"
          f" middle_pass={passed} hits={hits}")


if __name__ == "__main__":
    solve(int(sys.argv[1]), int(sys.argv[2]))
