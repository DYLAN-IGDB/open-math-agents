"""严格排除 A136863 的非相邻输入中最高两个非零位距离 b=2..16 的全部整数。"""
from a136863_leading import ceiling_allowed

def check_gap(b):
    pending = [10**b + 7]
    depth = b
    visited = 0
    while pending:
        following = []
        for prefix in pending:
            visited += 1
            square = prefix * prefix
            lower = ceiling_allowed(square)
            if square == lower:
                raise RuntimeError(f"发现合格整数 {prefix}，平方为 {square}")
            tail_num = 70 if prefix % 10 == 0 else 7
            if 99**2 * lower > (99*prefix + tail_num)**2:
                continue
            following.append(prefix*10)
            if prefix % 10 == 0:
                following.extend(prefix*10+d for d in (1,4,7))
        pending = following
        depth += 1
    return visited, depth

if __name__ == "__main__":
    for gap in range(2, 17):
        visited, depth = check_gap(gap)
        print(f"b={gap}: {visited} prefixes, queue empty at depth {depth}")
