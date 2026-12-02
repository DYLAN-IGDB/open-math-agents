"""复核 A136863 中至多五个非零十进制位的全部解。仅需 Python 3。"""

from itertools import combinations, product

ALLOWED = frozenset("0147")
NONZERO = (1, 4, 7)


def all_digits_allowed(value):
    return all(digit in ALLOWED for digit in str(value))


def representative_bound(k):
    """个位固定在 0，其余 k 个指数中的最大指数界。"""
    return 4 * k * 2 ** (k - 1)


def enumerate_patterns(k, bound):
    """检查所有 k+1 个非零位的规范代表；最低位固定为 1。"""
    powers = [10**i for i in range(bound + 1)]
    witnesses = []
    terminal_count = 0

    def visit(prefix, top, remaining):
        nonlocal terminal_count
        square_digits = str(prefix * prefix)[::-1]
        first_bad = next((i for i, c in enumerate(square_digits) if c not in ALLOWED), None)
        if remaining == 0:
            terminal_count += 1
            if first_bad is None:
                witnesses.append(prefix)
            return

        # 更高的输入位不会改变平方在该位以下的任何数字。
        last = bound - remaining + 1
        if first_bad is not None:
            last = min(last, first_bad)
        for pos in range(top + 1, last + 1):
            old = int(square_digits[pos]) if pos < len(square_digits) else 0
            for digit in NONZERO:
                # 加入 digit * 10**pos 后，该位精确增加 2*digit (mod 10)。
                if str((old + 2 * digit) % 10) in ALLOWED:
                    visit(prefix + digit * powers[pos], pos, remaining - 1)

    visit(1, 0, k)
    return terminal_count, sorted(witnesses)


def brute_force(k, bound):
    """独立复核小界；直接枚举位置及数字，不做前缀剪枝。"""
    powers = [10**i for i in range(bound + 1)]
    witnesses = []
    for pos in combinations(range(1, bound + 1), k):
        for ds in product(NONZERO, repeat=k):
            x = 1 + sum(d * powers[i] for i, d in zip(pos, ds))
            if all_digits_allowed(x*x):
                witnesses.append(x)
    return sorted(witnesses)


if __name__ == "__main__":
    print("非零位数 | 最大指数界 | 终端候选数 | 合格代表")
    for k in range(1, 5):
        bound = representative_bound(k)
        count, found = enumerate_patterns(k, bound)
        if k <= 3 and found != brute_force(k, bound):
            raise RuntimeError("直接枚举和前缀枚举不一致")
        print(f"{k+1:8d} | {bound:10d} | {count:10d} | {found}")
