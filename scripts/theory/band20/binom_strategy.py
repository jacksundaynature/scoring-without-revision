"""Test the explicit 'binomial' strategy for worst-case top-K separation (objective C1):
an item arriving at time t (1-based) that enters the current top K at position j
(1 = best) gets label 1 + C(t, K - j + 1); any other item gets label 1.
Checks, over all n! arrival orders: (i) top-K separated (C1), (ii) weak order-preservation
(C3), (iii) max label used = C(n,K) + 1.
Usage: python3 binom_strategy.py NMAX KMAX"""
import sys
from itertools import permutations
from math import comb

NMAX = int(sys.argv[1]); KMAX = int(sys.argv[2])
for K in range(1, KMAX + 1):
    for n in range(K + 1, NMAX + 1):
        ok1 = ok3 = True; mx = 0
        for perm in permutations(range(n)):
            seen = []; lab = {}
            for t, v in enumerate(perm, 1):
                r = sum(1 for u in seen if u > v)          # number of better seen items
                lab[v] = 1 + comb(t, K - r) if r < K else 1
                seen.append(v)
            mx = max(mx, max(lab.values()))
            top = [lab[v] for v in range(n - K, n)]
            rest = [lab[v] for v in range(n - K)]
            if min(top) <= max(rest): ok1 = False
            labs = [lab[v] for v in range(n)]
            if any(labs[i] > labs[i + 1] for i in range(n - 1)): ok3 = False
        print("K=%d n=%d  C1 always: %s  order-preserving always: %s  max label %d  C(n,K)+1=%d"
              % (K, n, ok1, ok3, mx, comb(n, K) + 1), flush=True)
