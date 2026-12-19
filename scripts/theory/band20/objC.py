"""Objective C: select the true top K (default K=3) by score.

Model as in the paper: n items, uniformly random arrival order, labels 1..m fixed on
arrival, judge sees only relative ranks.
  C1: every true-top-K item has a label strictly above every other item's label.
  C2: C1 and the true best has the unique highest label.
  C3: C1, and the labelling is weakly order-preserving (no inversions; ties allowed).
  C4: C2 and weakly order-preserving.
Reduction (proved in the notes): items currently ranked below K-th among those seen can
never re-enter the top K, so the only relevant data are the labels (y_1..y_K) of the
current top K (in true order) and M = max label of the other items (0 if none).  An item
arriving below the current K-th is optimally labelled 1 (C1/C2) or with the label just
below it (C3/C4); in both cases M <- max(M,1).
Exact rational DP.
Usage: python3 objC.py n m [K]
"""
import sys
from fractions import Fraction as Fr
from functools import lru_cache

sys.setrecursionlimit(100000)


def make(n, m, K, obj):
    order = obj in ("C3", "C4")
    uniq = obj in ("C2", "C4")

    def final(top, M):
        if len(top) < K:
            return 0          # n < K: not applicable
        if min(top) <= M:
            return 0
        if uniq and K >= 2 and any(y >= top[0] for y in top[1:]):
            return 0
        return 1

    def choices(top, M, j):
        if not order:
            return range(1, m + 1)
        hi = top[j - 1] if j > 0 else m
        lo = top[j] if j < len(top) else (M if M > 0 else 1)
        return range(max(lo, 1), hi + 1)

    @lru_cache(maxsize=None)
    def V(k, top, M):
        if k == n:
            return Fr(final(top, M))
        tot = Fr(0)
        for j in range(k + 1):
            tot += best(k, top, M, j)[0]
        return tot / (k + 1)

    @lru_cache(maxsize=None)
    def best(k, top, M, j):
        """(value, list of optimal labels) for an arrival at slot j (0 = new best)"""
        if j >= K:
            return V(k + 1, top, max(M, 1)), [None]
        vals = []
        for x in choices(top, M, j):
            t = top[:j] + (x,) + top[j:]
            M2 = M
            if len(t) > K:
                M2 = max(M, t[K]); t = t[:K]
            vals.append((V(k + 1, t, M2), x))
        mx = max(v for v, _ in vals)
        return mx, [x for v, x in vals if v == mx]

    return V, best


if __name__ == "__main__":
    n = int(sys.argv[1]); m = int(sys.argv[2]); K = int(sys.argv[3]) if len(sys.argv) > 3 else 3
    for obj in ("C1", "C2", "C3", "C4"):
        V, best = make(n, m, K, obj)
        v = V(0, (), 0)
        fl = best(0, (), 0, 0)[1]
        firstvals = []
        for x in range(1, m + 1):
            firstvals.append(V(1, (x,), 0))
        print("%s n=%d m=%d K=%d  V=%s (%.6f)  optimal first labels %s (scores %s)"
              % (obj, n, m, K, v, float(v), fl, [79 + x for x in fl] if m == 20 else ""))
        print("   value by first label:", " ".join("%d:%.4f" % (x + 1, float(w)) for x, w in enumerate(firstvals)))
        sys.stdout.flush()
