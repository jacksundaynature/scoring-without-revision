"""Rule comparison with N fields and paired standard errors (after ANS-293).
usage: python3 rules24k.py N seed.  Same field model as finalorder.rules; per-draw values kept for paired SEs."""
import sys, numpy as np, game as G
IDX = {p: s for s, p in enumerate(G.ASSIGN)}
N = int(sys.argv[1]); seed = int(sys.argv[2])
rng = np.random.default_rng(seed)
mechs = [("none", G.params()), ("additive a=(0,.1,.2)", G.params(a=[0, .1, .2])),
         ("additive a=(0,.25,.5)", G.params(a=[0, .25, .5])), ("contrast gamma=0.5", G.params(gamma=0.5)),
         ("lam=(0,0,1.0), a=(0,.05,.1)", G.params(lam=[0, 0, 1.0], a=[0, .05, .1]))]
Q = rng.normal(0, 1, (N, 10)); C = rng.normal(0, 1, (N, 10)); E = rng.normal(0, 1, (N, 9, 10))
RULES = ("choice", "lottery", "fixed", "reverse")
for J in (7, 9):
    S1 = Q + 0.5 * C + 0.83 * E[:, :J, :].mean(1)
    for name, P in mechs:
        V = np.zeros((N, 4, 3))   # rule x (best finalist wins, best of field wins, rank-1 wins)
        for t in range(N):
            top = np.argsort(-S1[t])[:3]; qf = Q[t, top]
            W = G.win_matrix(qf, P, J)
            b = int(np.argmax(qf)); fin = float(int(np.argmax(Q[t])) in top)
            rows = (W[IDX[G.spe(W)[0]]], W.mean(0), W[IDX[(2, 1, 0)]], W[IDX[G.spe(W, order=(2, 1, 0))[0]]])
            for r, w in enumerate(rows): V[t, r] = (w[b], w[b] * fin, w[0])
        m = V.mean(0); se = V.std(0, ddof=1) / np.sqrt(N)
        print(f"J={J} {name} N={N} seed={seed}")
        for r in range(4):
            print(f"  {RULES[r]:8s} best-finalist {m[r,0]:.4f}({se[r,0]:.4f})  best-of-field {m[r,1]:.4f}({se[r,1]:.4f})  rank-1 {m[r,2]:.4f}({se[r,2]:.4f})")
        for a, b in ((0, 1), (0, 2), (1, 2), (2, 3), (1, 3)):
            D = V[:, a] - V[:, b]; dm = D.mean(0); ds = D.std(0, ddof=1) / np.sqrt(N)
            print(f"  {RULES[a]}-{RULES[b]}: best-finalist {dm[0]:+.6f}({ds[0]:.6f})  best-of-field {dm[1]:+.6f}({ds[1]:.6f})  rank-1 {dm[2]:+.6f}({ds[2]:.6f})")
        sys.stdout.flush()
