"""Exact checks of the counting statements of section A (no simulation).
(1) faces of type (k0, n-k0): number C(n,k0), vertices k0!(n-k0)!, induced graph connected, and the
    only edge labels leaving a face are k0;  (2) quotient graph = Johnson graph J(n,k0) and each pair of
    adjacent faces is joined by (k0-1)!(n-k0-1)! edges;  (3) general composition alpha: faces of type alpha
    and boundary-label fraction (r-1)/(n-1).  Checked by enumeration for n <= 8 and by formula for n = 10."""
import itertools, math
from collections import Counter
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from perm_enum import all_orders, lex_rank


def check(n, alpha):
    W = all_orders(n); N = len(W)
    cuts = np.cumsum(alpha)[:-1]                 # block boundaries (labels)
    blocks = np.split(np.arange(n), cuts)
    key = np.zeros(N, np.int64)
    for t, B in enumerate(blocks):
        key += (t + 1) * 0 + ((1 << W[:, B].astype(np.int64)).sum(1)) * (1 << (n * t))
    rows, cols, leave = [], [], Counter()
    pair_edges = Counter()
    for k in range(n - 1):
        Wk = W.copy(); Wk[:, [k, k + 1]] = Wk[:, [k + 1, k]]
        nb = lex_rank(Wk)
        same = key == key[nb]
        leave[k + 1] = int((~same).sum() // 2)
        m = same & (np.arange(N) < nb); rows.append(np.nonzero(m)[0]); cols.append(nb[m])
        if len(alpha) == 2:
            for a, b in zip(key[~same].tolist(), key[nb[~same]].tolist()): pair_edges[(min(a, b), max(a, b))] += 1
    G = coo_matrix((np.ones(sum(len(r) for r in rows)), (np.concatenate(rows), np.concatenate(cols))), shape=(N, N))
    comps, lab = connected_components(G, directed=False)
    faces = len(np.unique(key))
    expect_faces = math.factorial(n) // math.prod(math.factorial(a) for a in alpha)
    sizes = set(Counter(key).values())
    labels_leaving = sorted(k for k, v in leave.items() if v > 0)
    frac = sum(leave.values()) / (N * (n - 1) / 2)
    print(f"n={n} alpha={alpha}: faces={faces} (formula {expect_faces}), components={comps}, sizes={sizes} "
          f"(formula {math.prod(math.factorial(a) for a in alpha)}), labels leaving faces={labels_leaving} "
          f"(block boundaries {cuts.tolist()}), boundary fraction={frac:.6f} (formula {(len(alpha)-1)/(n-1):.6f})")
    if len(alpha) == 2:
        k0 = alpha[0]; mask = (1 << n) - 1
        ok = all(bin((a & mask) ^ (b & mask)).count("1") == 2 for a, b in pair_edges)
        print(f"   quotient: {len(pair_edges)} adjacent face pairs (Johnson J({n},{k0}) has {math.comb(n,k0)*k0*(n-k0)//2}), "
              f"all differ by one exchange: {ok}; edges per pair = {set(v//2 for v in pair_edges.values())} "
              f"(formula {math.factorial(k0-1)*math.factorial(n-k0-1)})")


for n, alpha in [(5, (3, 2)), (6, (3, 3)), (7, (3, 4)), (8, (3, 5)), (7, (1, 2, 4)), (8, (2, 3, 3)), (7, (1, 1, 5))]:
    check(n, alpha)
n, k0 = 10, 3
J = math.comb(n, k0) * k0 * (n - k0) // 2
per = math.factorial(k0 - 1) * math.factorial(n - k0 - 1)
print(f"n=10, k0=3: facets of type (3,7) = {math.comb(10,3)}, vertices each = {math.factorial(3)*math.factorial(7)}, "
      f"all facets = {2**10-2}; label-3 edges = {math.factorial(10)//2}; Johnson J(10,3) edges = {J}, "
      f"edges per adjacent pair = {per}, product = {J*per}; all edges = {math.factorial(10)*9//2}")
