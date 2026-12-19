"""Objective B: minimise the expected number of tied pairs.

Same arrival model as dp_perfect.py.  The judge never inverts an order
(weakly order-preserving labels); when the new item falls between two items
whose labels are adjacent integers (or beyond an extreme label m or 1), it must
share a label with a neighbour.  Items sharing a label form a block; a new item
falling strictly inside a block must join it.  Cost of joining a block of size
c is c (new tied pairs).  Final cost = sum over blocks C(c,2).

State: tuple (g0, c1, g1, c2, ..., cd, gd): free-label gaps g_i and block sizes c_i.
W(state, r) = minimal expected future number of tied pairs, r items to come.
Usage: python3 dp_ties.py n m      (prints W and the optimal first labels)
"""
import sys
from fractions import Fraction
from functools import lru_cache

sys.setrecursionlimit(100000)


def canon(s):
    r = s[::-1]
    return s if s <= r else r


def options(s, i):
    """actions when the new item falls in gap slot at index i (even index):
    returns list of (cost, new_state)"""
    g = s[i]
    out = []
    # join left block / right block
    if i - 1 >= 0:
        c = s[i - 1]
        out.append((c, s[:i - 1] + (c + 1,) + s[i:]))
    if i + 1 < len(s):
        c = s[i + 1]
        out.append((c, s[:i + 1] + (c + 1,) + s[i + 2:]))
    for a in range(g):
        out.append((0, s[:i] + (a, 1, g - 1 - a) + s[i + 1:]))
    return out


def W(s, r):
    """cap: a gap with >= 2^r - 1 free labels absorbs the r remaining items
    tie-free, so its size beyond 2^r - 1 is irrelevant."""
    if r == 0:
        return Fraction(0)
    cap = (1 << r) - 1
    s = canon(tuple(min(x, cap) if i % 2 == 0 else x for i, x in enumerate(s)))
    return _W(s, r)


@lru_cache(maxsize=None)
def _W(s, r):
    k = sum(s[1::2])          # items placed
    tot = Fraction(0)
    for i in range(0, len(s), 2):          # gap slots
        best = None
        for cost, t in options(s, i):
            v = cost + W(canon(t), r - 1)
            if best is None or v < best:
                best = v
        tot += best
    for i in range(1, len(s), 2):          # internal slots of blocks
        c = s[i]
        if c >= 2:
            t = s[:i] + (c + 1,) + s[i + 1:]
            tot += (c - 1) * (c + W(canon(t), r - 1))
    return tot / (k + 1)


def first_labels(n, m):
    vals = [W(canon((a, 1, m - 1 - a)), n - 1) for a in range(m)]
    mn = min(vals)
    return mn, [a + 1 for a in range(m) if vals[a] == mn], vals


if __name__ == "__main__":
    n = int(sys.argv[1]); m = int(sys.argv[2])
    mn, fl, vals = first_labels(n, m)
    print(n, m, mn, float(mn), fl)
