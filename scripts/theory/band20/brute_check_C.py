"""Brute-force check of the objC.py reduction: full state = labels of all seen items in
true order (no reduction).  Small n, m only."""
import sys
from fractions import Fraction as Fr
from functools import lru_cache
from objC import make

def brute(n, m, K, obj):
    order = obj in ("C3", "C4"); uniq = obj in ("C2", "C4")
    @lru_cache(maxsize=None)
    def V(lab):
        k = len(lab)
        if k == n:
            top = lab[-K:]; rest = lab[:-K]
            if min(top) <= (max(rest) if rest else 0): return Fr(0)
            if uniq and any(y >= lab[-1] for y in lab[:-1]): return Fr(0)
            return Fr(1)
        tot = Fr(0)
        for j in range(k + 1):          # insert at index j (true order ascending)
            lo = lab[j - 1] if (order and j > 0) else 1
            hi = lab[j] if (order and j < k) else m
            tot += max(V(lab[:j] + (x,) + lab[j:]) for x in range(lo, hi + 1))
        return tot / (k + 1)
    return V(())

bad = 0
for K in (1, 2, 3):
    for n in range(K, 7):
        for m in range(1, 7):
            for obj in ("C1", "C2", "C3", "C4"):
                a = brute(n, m, K, obj); b = make(n, m, K, obj)[0](0, (), 0)
                if a != b:
                    bad += 1; print("MISMATCH", K, n, m, obj, a, b)
print("mismatches:", bad)
