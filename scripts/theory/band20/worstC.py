"""Worst case (adversarial arrival order) for objective C: the largest n such that the judge
can guarantee C1 (resp. C2, C3, C4) for every arrival order.  Uses the objC reduction
(checked against brute force in brute_check_C.py); here the adversary picks the slot.
Usage: python3 worstC.py MMAX KMAX
"""
import sys
from functools import lru_cache
sys.setrecursionlimit(100000)


def thr(m, K, obj, NCAP=80):
    order = obj in ("C3", "C4"); uniq = obj in ("C2", "C4")

    def ok_final(top, M):
        if min(top) <= M: return False
        if uniq and K >= 2 and any(y >= top[0] for y in top[1:]): return False
        return True

    @lru_cache(maxsize=None)
    def W(r, top, M, k):
        # r arrivals still to come; k = number seen (only min(k, K+1) matters)
        if r == 0:
            return ok_final(top, M)
        for j in range(min(k, K) + 1):      # slots >= K behave identically
            if j >= K:
                if not W(r - 1, top, max(M, 1), min(k + 1, K + 1)): return False
                continue
            hi = top[j - 1] if (order and j > 0) else m
            lo = (top[j] if j < len(top) else max(M, 1)) if order else 1
            good = False
            for x in range(max(lo, 1), hi + 1):
                t = top[:j] + (x,) + top[j:]; M2 = M
                if len(t) > K: M2 = max(M, t[K]); t = t[:K]
                if W(r - 1, t, M2, min(k + 1, K + 1)):
                    good = True; break
            if not good: return False
        return True

    best = K - 1
    for n in range(K, NCAP):
        if W(n, (), 0, 0): best = n
        else: break
    return best


if __name__ == "__main__":
    MMAX = int(sys.argv[1]); KMAX = int(sys.argv[2])
    for obj in ("C1", "C2", "C3", "C4"):
        for K in range(1, KMAX + 1):
            row = [thr(m, K, obj) for m in range(1, MMAX + 1)]
            print(obj, "K=%d" % K, "n*(m), m=1..%d:" % MMAX, row, flush=True)
