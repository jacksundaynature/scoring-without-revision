"""Band m=20 (scores 80..99 <-> labels 1..20, score = 79 + label).
Objective A (strict order) and objective B (fewest tied pairs): exact optimal values,
optimal first labels, and exact distributions (number of tied pairs, number of distinct
scores) under the optimal policies, by forward propagation over sorted label tuples.
Policies: A = heap-low (heap split, smaller gap below; empty gap -> join the neighbouring
block of smaller size, left on equality), also heap-high; B = ties-optimal (lowest label
among optimal actions).
Usage: python3 objAB.py n
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.setrecursionlimit(100000)
from fractions import Fraction as Fr
from math import comb
import dp_perfect as DP
import dp_ties as DT
import positions_lib as PL

m = 20
n = int(sys.argv[1])
PL.set_m(m)


def heap_split(g):
    H = (g + 1).bit_length() - 1
    s = max(2 ** (H - 1) - 1, g - 2 ** H) if H >= 1 else 0
    return s, g - 1 - s


def heap_choice(lab, j, high):
    left = lab[j - 1] if j > 0 else 0
    right = lab[j] if j < len(lab) else m + 1
    if left == right:
        return left
    g = right - left - 1
    if g == 0:
        cl = lab.count(left) if left >= 1 else 10 ** 9
        cr = lab.count(right) if right <= m else 10 ** 9
        return left if cl <= cr else right
    s, t = heap_split(g)
    return left + 1 + (t if high else s)


def forward(policy):
    dist = {(): Fr(1)}
    for k in range(n):
        nd = {}
        for lab, p in dist.items():
            q = p / (k + 1)
            for j in range(k + 1):
                if policy == "B":
                    x = PL.ties_choice(lab, j, n - k - 1)
                else:
                    x = heap_choice(lab, j, policy == "Ahigh")
                t = lab[:j] + (x,) + lab[j:]
                nd[t] = nd.get(t, 0) + q
        dist = nd
    ties = {}; dist_d = {}; strict = Fr(0)
    for lab, p in dist.items():
        c = {}
        for x in lab:
            c[x] = c.get(x, 0) + 1
        tp = sum(comb(v, 2) for v in c.values())
        ties[tp] = ties.get(tp, 0) + p
        dist_d[len(c)] = dist_d.get(len(c), 0) + p
        if tp == 0:
            strict += p
    return ties, dist_d, strict


if __name__ == "__main__":
    vA, fA, _ = DP.best_first(n, m)
    print("n=%d m=%d  A: V=%s (%.6f) L=%s optimal first labels %s scores %s"
          % (n, m, vA, float(vA), DP.L(n, m), fA, [79 + a for a in fA]))
    wB, fB, valsB = DT.first_labels(n, m)
    print("B: min E[tied pairs]=%s (%.6f) optimal first labels %s scores %s"
          % (wB, float(wB), fB, [79 + a for a in fB]))
    print("B: E[tied pairs] by first label:", " ".join("%d:%.4f" % (a + 1, float(v)) for a, v in enumerate(valsB)))
    for pol in ("Alow", "Ahigh", "B"):
        ties, dd, strict = forward(pol)
        et = sum(k * p for k, p in ties.items())
        ed = sum(k * p for k, p in dd.items())
        print("policy %s: P(strict)=%s (%.6f)  E[tied pairs]=%s (%.6f)  E[distinct]=%s (%.4f)"
              % (pol, strict, float(strict), et, float(et), ed, float(ed)))
        print("  tied-pairs distribution:", " ".join("%d:%.5f" % (k, float(ties[k])) for k in sorted(ties)))
        print("  distinct-scores distribution:", " ".join("%d:%.5f" % (k, float(dd[k])) for k in sorted(dd)))
