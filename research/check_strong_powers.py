"""核验三个强伪完全数的幂。仅使用 Python 标准库和整数运算。

JSON 中每个 d 表示一对 {d, N//d}，若 d*d=N 则只取 d 一次。
每组内部对的和为 N−1，加上端点 {1,N} 后得到总和 2N。

记 E 是某个固定底数 n 的极强指数集合，即 n^k 有含端点的表示。
Wang–Zelinsky 定理 5 表明，E 对正整数倍封闭。定理 12 表明，
a,b 属于 E 时，2a+b 属于 E。因此 2,3,5 属于 E 就足够：
所有正偶数来自 2，奇数 3、5 已有证书，任一奇数 k≥7
可从 k−4 递推，并用 2·2+(k−4)=k。换言之，3、5 加任意
非负四的倍数已覆盖所有大于 1 的奇数。
论文为 https://arxiv.org/html/2609.36068v3 。

也可直接构造这些幂的表示。记 S、T 分别为 a、b 的含端点表示，
其中 a,b>1。合并 S 去掉 a、a 倍的 T 去掉两个端点后的集合、
ab 倍的 S 去掉 1 后的集合。三个区间互不相交，头尾互补，中间
自互补，和为 a+(ab−a)+ab(2a−1)=2a²b。这给出 a²b 的含
端点表示。单取 S 去掉 a 和 a 倍的 S 去掉 1 后的集合即得
a² 的含端点表示。于是证书 2 生成指数 4，再从 2、3、4、5
各自反复加 4 即可。
"""

from json import loads
from math import isqrt
from pathlib import Path


BASES = (163920, 391320, 517020)
EXPONENTS = (2, 3, 5)
DATA = Path(__file__).with_name("strong_powers_certificates.json")


def check_base(n):
    """在全部内部互补对上作精确子集和，核查原数强、且不极强。"""
    reachable = 1
    for d in range(2, isqrt(n) + 1):
        if n % d == 0:
            weight = d if d * d == n else d + n // d
            reachable |= reachable << weight
    strong_without_endpoints = (reachable >> (2 * n)) & 1
    strong_with_endpoints = (reachable >> (n - 1)) & 1
    if not strong_without_endpoints or strong_with_endpoints:
        raise ValueError(f"底数 {n} 的检查结果与命题不符")


def check_certificate(n, k, representatives):
    value = n ** k
    selected = {1, value}
    for d in representatives:
        if type(d) is not int or d < 2 or d * d > value or value % d:
            raise ValueError(f"{n}^{k} 的代表元 {d} 不是合格的内部因子")
        pair = {d, value // d}
        if not selected.isdisjoint(pair):
            raise ValueError(f"{n}^{k} 的因子对 {pair} 重复")
        selected.update(pair)
    if sum(selected) != 2 * value:
        raise ValueError(f"{n}^{k} 的证书总和错误")
    return len(representatives), len(selected), sum(selected)


def main():
    data = loads(DATA.read_text(encoding="utf-8"))
    if set(data) != {str(n) for n in BASES}:
        raise ValueError("证书中的底数不完整")
    for n in BASES:
        check_base(n)
        print(f"{n} 强，所有表示均不含两端点")
        blocks = data[str(n)]
        if set(blocks) != {str(k) for k in EXPONENTS}:
            raise ValueError(f"底数 {n} 的指数不完整")
        for k in EXPONENTS:
            pairs, count, total = check_certificate(n, k, blocks[str(k)])
            print(f"  指数 {k}，内部代表 {pairs} 个，选取 {count} 个因子，总和 {total}")


if __name__ == "__main__":
    main()

