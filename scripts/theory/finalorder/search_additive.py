"""Search for violations of "rank 1 last, rank 2 middle" under purely additive position effects
(a1 < a2 < a3), plurality voting, ties to the better first-round rank.  Grid over qualities, effects,
J and tau.  Reports every grid point where the SPE path differs, and the smallest margins."""
import itertools, numpy as np, game as G
viol = []; n = 0
for J in (7, 9):
    for tau in (0.0, 0.5):
        for a in ([0, .05, .1], [0, .15, .3], [0, .3, .6], [0, .02, .3], [0, .28, .3]):
            for d12 in (-1.0, -0.5, 0.0, 0.25, 0.5, 1.0, 2.0, 3.0):
                for d23 in (-1.0, -0.5, 0.0, 0.25, 0.5, 1.0, 2.0, 3.0):
                    q = np.array([d12 + d23, d23, 0.0])
                    P = G.params(a=a, tau=tau)
                    W = G.win_matrix(q, P, J)
                    path, ind = G.spe(W)
                    n += 1
                    if path != (2, 1, 0):
                        viol.append((J, tau, a, d12, d23, path, W.round(4).tolist()))
print(f"grid points {n}, violations {len(viol)}")
for v in viol: print(v)
