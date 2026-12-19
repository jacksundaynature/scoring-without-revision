"""Minimal winning gap vectors for the worst-case top-K game (C3 form, order-preserving).
State: M (floor) <= y_K <= ... <= y_1 <= m; gaps g_0 = y_K - M, g_1 = y_{K-1} - y_K, ...,
g_{K-1} = y_1 - y_2, g_K = m - y_1.  r arrivals remain; the top K is already full.
Prints the minimal (componentwise) winning gap vectors for each r.
Usage: python3 win_region.py K RMAX GMAX"""
import sys
from functools import lru_cache
from itertools import product
K = int(sys.argv[1]); RMAX = int(sys.argv[2]); GMAX = int(sys.argv[3])


@lru_cache(maxsize=None)
def W(r, g):
    # g = (g_0, ..., g_K); positions: y_K = M + g_0, etc.
    if r == 0:
        return g[0] >= 1
    # arrival below the top K: M <- max(M,1); with M >= 1 assumed after first arrival, no change
    if not W(r - 1, g):
        return False
    # arrival entering at top position j (1 = best, K = K-th): it lands in the gap above y_j,
    # i.e. between y_{j} and y_{j-1} (y_0 = m): gap index K - j + 1 ... handle generally
    ys = []
    for j in range(1, K + 1):
        # gap between y_j (below) and y_{j-1} (above) is g[K - j + 1]
        gi = K - j + 1
        G = g[gi]
        good = False
        for a in range(0, G + 1):         # new label = y_j + a  (0..G)
            # new gaps before demotion: split gap gi into (a, G - a) with new item in between
            ng = list(g[:gi]) + [a, G - a] + list(g[gi + 1:])
            # demote y_K: floor M <- y_K, merge g_0 into floor: new g_0 = ng[1] (gap above y_K)
            ng2 = tuple(ng[1:])
            if W(r - 1, ng2):
                good = True; break
        if not good:
            return False
    return True


for r in range(0, RMAX + 1):
    wins = [g for g in product(range(GMAX + 1), repeat=K + 1) if W(r, g)]
    minimal = [g for g in wins if not any(h != g and all(h[i] <= g[i] for i in range(K + 1)) for h in wins)]
    print("r=%d minimal winning gaps (g0=y_K-M, ..., gK=m-y_1):" % r, sorted(minimal), flush=True)
