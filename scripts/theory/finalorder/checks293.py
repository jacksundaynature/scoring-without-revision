"""Checks added after referee report ANS-293.
(1) strict (S): win probability of act i as a function of t (means m+t, m-t for i, j; third mean fixed),
    random configurations, conditional on no common noise and with common noise.
(2) tie-priority asymmetry at equal qualities, zero slot effects.
(3) contrast example where rank 1 does not take the middle slot.
(4) dominant example: rank 1's loss probabilities in each slot (complement computed directly)."""
import numpy as np, game as G
IDX = {p: s for s, p in enumerate(G.ASSIGN)}
LAB = {p: "".join("123"[x] for x in p) for p in G.ASSIGN}


def win_t(J, sig, tau, means3, i, j, ts):
    """P(i wins) as means (i,j) = (m+t, m-t). means3: base means by rank; implemented via prior with a=0."""
    out = []
    m = (means3[i] + means3[j]) / 2
    for t in ts:
        mu = np.array(means3, float); mu[i] = m + t; mu[j] = m - t
        W = G.win_matrix(mu, G.params(tau=tau, sigma=sig), J)
        out.append(W[0, i])
    return np.array(out)


rng = np.random.default_rng(293)
ts = np.linspace(-2, 2, 41)
nconf = 0; ninc = 0; nflat = 0; minrel = np.inf; nneg = 0
for c in range(400):
    J = int(rng.choice([1, 2, 3, 4, 5, 7, 9, 11])); sig = float(rng.choice([0.3, 0.83, 2.0]))
    tau = float(rng.choice([0.0, 0.5])); mu = rng.normal(0, 1.2, 3)
    i, j = rng.choice(3, 2, replace=False)
    w = win_t(J, sig, tau, mu, int(i), int(j), ts)
    d = np.diff(w); nconf += 1
    ok = (w[:-1] > 1e-9) & (w[1:] < 1 - 1e-9)
    ninc += int((d[ok] > 0).sum()); nflat += int((~ok).sum()); nneg += int((d[ok] <= 0).sum())
    if ok.any(): minrel = min(minrel, (d[ok] / np.minimum(w[1:][ok], 1 - w[:-1][ok])).min())
print(f"(1) configurations {nconf}, t-steps 40 each (step 0.1), J in {{1,2,3,4,5,7,9,11}}")
print(f"    steps with W in (1e-9, 1-1e-9): increases {ninc}, non-increases {nneg}; saturated steps skipped {nflat}")
print(f"    smallest relative increase among unsaturated steps: {minrel:.3e}")

for J in (7, 9):
    W = G.win_matrix([0, 0, 0], G.params(), J)
    print(f"(2) J={J}, equal q, a=0: P(win) by rank = {W[0].round(6).tolist()} (same in all six assignments: {np.allclose(W, W[0])})")

W = G.win_matrix([-3, .3, 0], G.params(gamma=0.5), 9)
path, _ = G.spe(W)
print(f"(3) contrast gamma=0.5, q=(-3,.3,0), J=9: SPE {LAB[path]}; P(r1 wins) on path {W[IDX[path],0]:.8f}; "
      f"after rank 1 takes the middle (rank 2 then takes the last slot, 231): {W[IDX[(1, 2, 0)],0]:.8f}")
for p in ((1, 2, 0), (1, 0, 2)):
    print(f"    W[{LAB[p]}] = {W[IDX[p]].round(8).tolist()}")

P = G.params(a=[0, .1, .2], tau=0.0, sigma=0.5)
W = G.win_matrix([4.0, 0.0, -0.5], P, 9)
print("(4) dominant q=(4,0,-0.5): P(r2 wins), P(r3 wins) by assignment (double precision, tail sums):")
for s, p in enumerate(G.ASSIGN):
    print(f"    {LAB[p]}: {W[s,1]:.6e}  {W[s,2]:.6e}")
loss = W[:, 1] + W[:, 2]
# backward induction on rank 1's loss probability (avoid 1 - tiny)
Wl = np.c_[-loss, W[:, 1], W[:, 2]]
print(f"    SPE from loss probabilities, exact comparisons (tol=0): {LAB[G.spe(Wl, tol=0.0)[0]]}, flag of any exact tie: {G.spe(Wl, tol=0.0)[1]}")
print(f"    rank 1 loss if it takes slot 3 / 2 / 1 (rank 2 best-responds): {loss[IDX[(2,1,0)]]:.4e} / {loss[IDX[(1,2,0)]]:.4e} / {loss[IDX[(0,2,1)]]:.4e}")
