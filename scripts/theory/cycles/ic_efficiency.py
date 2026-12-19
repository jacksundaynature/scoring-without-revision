"""Impartial culture, 3 alternatives: Condorcet efficiency of plurality and Borda (P(rule picks the
Condorcet winner | one exists)), and P(plurality != Borda), by Monte Carlo over the 6-order counts.
Ties in plurality/Borda are broken uniformly at random.  usage: python3 ic_efficiency.py"""
import itertools
import numpy as np
O = list(itertools.permutations(range(3)))
pos = np.array([[o.index(i) for i in range(3)] for o in O])          # (6,3) rank position (0 best)
rng = np.random.default_rng(20261219)
R = 400000
for J in [5, 7, 9, 15, 51, 1001]:
    C = rng.multinomial(J, np.full(6, 1 / 6), size=R)                 # (R,6)
    beat = lambda a, b: (C * (pos[:, a] < pos[:, b])).sum(1) * 2 - J
    m = {(a, b): beat(a, b) for a in range(3) for b in range(3) if a != b}
    cw = np.full(R, -1)
    for a in range(3):
        b, c = [x for x in range(3) if x != a]
        cw[(m[(a, b)] > 0) & (m[(a, c)] > 0)] = a
    plu = (C @ (pos == 0)).astype(float) + 0.5 * rng.random((R, 3))
    bor = (C @ (2 - pos)).astype(float) + 0.5 * rng.random((R, 3))
    P, B = plu.argmax(1), bor.argmax(1); h = cw >= 0
    print(f"J={J:5d} P(CW exists)={h.mean():.4f}  CE(plurality)={(P[h]==cw[h]).mean():.4f}  CE(Borda)={(B[h]==cw[h]).mean():.4f}  P(plu!=Borda)={(P!=B).mean():.4f}")
