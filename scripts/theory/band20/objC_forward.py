"""Exact forward analysis for objective C (K = 3), m = 20.
(1) The C1- and C2-optimal policies (objC.make; lowest optimal label on ties):
    exact success probability and, for each arrival position k, the probability that
    a true-top-3 act appearing k-th 'passes' (its label exceeds every label of a
    non-top-3 act), i.e. P(pass and in top 3 at k) / (3/n).
(2) The same quantities for the objective-A policy (heap-low, heap-high) and the
    objective-B policy, plus their C1 / C2 success probabilities.
(3) The first moves of the C1-optimal policy (all optimal labels).
Usage: python3 objC_forward.py n
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.setrecursionlimit(100000)
from fractions import Fraction as Fr
from objC import make
import positions_lib as PL
from objAB import heap_choice  # noqa: E402  (objAB reads argv[1] = n; same n here)

n = int(sys.argv[1]); m = 20; K = 3
PL.set_m(m)


def c_policy(obj):
    V, best = make(n, m, K, obj)
    v0 = V(0, (), 0)
    return v0, best


def forward_C(best):
    # state: (top labels, top arrival indices, M)
    dist = {((), (), 0): Fr(1)}
    for k in range(n):
        nd = {}
        for (top, idx, M), p in dist.items():
            q = p / (k + 1)
            for j in range(k + 1):
                if j >= K:
                    key = (top, idx, max(M, 1))
                else:
                    x = min(best(k, top, M, j)[1])
                    t = top[:j] + (x,) + top[j:]; ii = idx[:j] + (k,) + idx[j:]; M2 = M
                    if len(t) > K:
                        M2 = max(M, t[K]); t = t[:K]; ii = ii[:K]
                    key = (t, ii, M2)
                nd[key] = nd.get(key, 0) + q
        dist = nd
    succ1 = succ2 = Fr(0); passk = [Fr(0)] * n
    for (top, idx, M), p in dist.items():
        ok = min(top) > M
        if ok: succ1 += p
        if ok and all(y < top[0] for y in top[1:]): succ2 += p
        for y, a in zip(top, idx):
            if y > M: passk[a] += p
    return succ1, succ2, [pk / Fr(K, n) for pk in passk]


def forward_labels(policy):
    # state: (labels in true order ascending, arrival indices ascending-by-value)
    dist = {((), ()): Fr(1)}
    for k in range(n):
        nd = {}
        for (lab, arr), p in dist.items():
            q = p / (k + 1)
            for j in range(k + 1):
                if policy == "B":
                    x = PL.ties_choice(lab, j, n - k - 1)
                else:
                    x = heap_choice(lab, j, policy == "Ahigh")
                key = (lab[:j] + (x,) + lab[j:], arr[:j] + (k,) + arr[j:])
                nd[key] = nd.get(key, 0) + q
        dist = nd
    succ1 = succ2 = Fr(0); passk = [Fr(0)] * n
    for (lab, arr), p in dist.items():
        top = lab[-K:]; M = max(lab[:-K])
        ok = min(top) > M
        if ok: succ1 += p
        if ok and all(y < lab[-1] for y in lab[:-1]): succ2 += p
        for y, a in zip(top, arr[-K:]):
            if y > M: passk[a] += p
    return succ1, succ2, [pk / Fr(K, n) for pk in passk]


def show(name, s1, s2, pk):
    print("%-8s C1=%s (%.6f)  C2=%s (%.6f)" % (name, s1, float(s1), s2, float(s2)))
    print("   P(pass | true top-3 act appears k-th), k=1..%d:" % n, " ".join("%.4f" % float(x) for x in pk))
    sys.stdout.flush()


if __name__ == "__main__":
    for obj in ("C1", "C2"):
        v0, best = c_policy(obj)
        s1, s2, pk = forward_C(best)
        show(obj + "-opt", s1, s2, pk)
        assert (s1 if obj == "C1" else s2) == v0
        if obj == "C1":
            print("   first moves of the C1-optimal policy (labels; score = 79 + label):")
            f = min(best(0, (), 0, 0)[1])
            print("   act 1: optimal", best(0, (), 0, 0)[1])
            for j in range(2):
                top = (f,)
                x2 = best(1, top, 0, j)[1]
                print("   act 2 %s act 1: optimal" % ("above" if j == 0 else "below"), x2)
                x = min(x2); t2 = top[:j] + (x,) + top[j:]
                for j3 in range(3):
                    print("      act 3 at slot %d (0 = new best) given labels %s: optimal %s"
                          % (j3, t2, best(2, t2, 0, j3)[1]))
    for pol in ("Alow", "Ahigh", "B"):
        show(pol, *forward_labels(pol))
