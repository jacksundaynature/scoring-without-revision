"""For each m: optimal first labels for every n<=m, their intersection,
and check V(n,m)==L(n,m) (clairvoyant relaxation).  Usage: python3 universal.py MMAX"""
import sys
from dp_perfect import best_first, L
M = int(sys.argv[1])
for m in range(1, M + 1):
    inter = None; allok = True; rows = []
    for n in range(1, m + 1):
        v, firsts, _ = best_first(n, m)
        allok &= (v == L(n, m))
        inter = set(firsts) if inter is None else inter & set(firsts)
        rows.append(firsts)
    print(m, "V==L for all n:", allok, "| universal first labels:", sorted(inter),
          "| gaps:", sorted({tuple(sorted((a - 1, m - a))) for a in inter}), flush=True)
