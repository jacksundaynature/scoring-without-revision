"""Objective A: probability of a strictly order-preserving labelling.

Model: n items with distinct true values arrive in uniformly random order.
Labels are integers 1..m. On arrival the judge sees only the relative rank of
the new item among those already seen and must fix its label forever.
State after k arrivals: the multiset of k+1 free-label gap sizes (sum m-k).
The new item falls into each of the k+1 gaps with probability 1/(k+1)
(independently of the past).  Gap size 0 -> failure.

V(G, r)  = optimal success probability (exact Fraction).
L(n, m)  = 'subtree-size-clairvoyant' relaxation (upper bound):
           L(n,m) = max_a (1/n) sum_j L(j,a) L(n-1-j, m-1-a).
Usage: python3 dp_perfect.py NMAX MMAX
"""
import sys
from fractions import Fraction
from functools import lru_cache

sys.setrecursionlimit(10000)


@lru_cache(maxsize=None)
def V(G, r):
    if r == 0:
        return Fraction(1)
    k1 = len(G)
    tot = Fraction(0)
    seen = {}
    for g in G:
        if g in seen:
            tot += seen[g]
            continue
        best = Fraction(0)
        if g > 0:
            rest = list(G)
            rest.remove(g)
            for a in range(0, (g - 1) // 2 + 1):
                H = tuple(sorted(rest + [a, g - 1 - a]))
                v = V(H, r - 1)
                if v > best:
                    best = v
        seen[g] = best
        tot += best
    return tot / k1


def best_first(n, m):
    """all optimal first labels (1-based) and their values"""
    vals = []
    for a in range(m):
        vals.append(V(tuple(sorted((a, m - 1 - a))), n - 1))
    mx = max(vals)
    return mx, [a + 1 for a in range(m) if vals[a] == mx], vals


@lru_cache(maxsize=None)
def L(n, m):
    if n == 0:
        return Fraction(1)
    if m < n:
        return Fraction(0)
    best = Fraction(0)
    for a in range(m):
        s = sum(L(j, a) * L(n - 1 - j, m - 1 - a) for j in range(n))
        if s > best:
            best = s
    return best / n


if __name__ == "__main__":
    NMAX = int(sys.argv[1]); MMAX = int(sys.argv[2])
    print("# n m  V(n,m)  float  optimal-first-labels  L(n,m)  V==L")
    for n in range(1, NMAX + 1):
        for m in range(n, MMAX + 1):
            v, firsts, _ = best_first(n, m)
            l = L(n, m)
            print(n, m, v, f"{float(v):.6f}", firsts, f"{float(l):.6f}", v == l, flush=True)
