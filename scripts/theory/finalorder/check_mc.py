"""Monte Carlo check of game.win_matrix (all mechanisms switched on)."""
import numpy as np, game as G
rng = np.random.default_rng(1)
P = G.params(a=[0, .15, .3], lam=[0, .1, .2], prior=[.2, .1, 0], gamma=0.3, tau=0.5)
q = np.array([0.3, 0.1, 0.0]); J = 7
Wm = G.win_matrix(q, P, J)
N = 400000
for s, pos in enumerate(G.ASSIGN[:3]):
    pos = np.array(pos)
    c = rng.standard_normal((N, 1, 3)); e = rng.standard_normal((N, J, 3))
    y = q + P["lam"][pos] * (q - q.mean()) + P["tau"] * c + P["a"][pos] + P["prior"] + P["sigma"] * e   # by rank
    yp = np.zeros_like(y); yp[..., pos] = y                       # by position
    xp = yp.copy(); xp[..., 1:] = yp[..., 1:] + P["gamma"] * (yp[..., 1:] - yp[..., :-1])
    x = xp[..., pos]                                              # back to rank
    v = np.stack([(x.argmax(-1) == r).sum(1) for r in range(3)], 1)
    w = np.argmax(v * 10 - np.arange(3), 1)
    print(pos.tolist(), "exact", Wm[s].round(4).tolist(), "MC", [round((w == r).mean(), 4) for r in range(3)])
