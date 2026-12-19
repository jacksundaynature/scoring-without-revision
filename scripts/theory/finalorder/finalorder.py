"""Final-round order choice: matrices, equilibrium checks, counterexamples, signalling, rule comparison.
usage: python3 finalorder.py matrices|swap|counter|signal|rules [N]
All quantities are in units of the SD of quality across the field.  Default noise: judge noise
sigma = 0.83, common (day) noise tau = 0.5.  Model properties only."""
import sys, itertools, numpy as np, game as G

IDX = {p: s for s, p in enumerate(G.ASSIGN)}
LAB = {p: "".join("123"[x] for x in p) for p in G.ASSIGN}   # slot of rank1, rank2, rank3


def show(W, title):
    print(title)
    print("  slots(r1 r2 r3)   P(r1 wins) P(r2 wins) P(r3 wins)")
    for s, p in enumerate(G.ASSIGN):
        print(f"  {LAB[p]}              {W[s,0]:.4f}     {W[s,1]:.4f}     {W[s,2]:.4f}")
    path, ind = G.spe(W)
    print(f"  SPE (choosers r1,r2,r3): {LAB[path]}  indifference on path: {ind}")
    path2, _ = G.spe(W, order=(2, 1, 0))
    print(f"  SPE (choosers r3,r2,r1): {LAB[path2]}")


def matrices():
    for J in (7, 9):
        for a in ([0, .1, .2], [0, .25, .5]):
            for d in (0.0, 0.25, 0.5, 1.0, 2.0):
                q = np.array([2 * d, d, 0.0])
                W = G.win_matrix(q, G.params(a=a), J)
                show(W, f"J={J} a={a} q=(2d,d,0) d={d} sigma=0.83 tau=0.5")


def swap():
    """Condition (S): an act that exchanges slots with another act and gets the later slot never loses.
    Also counts how often the third act's vote share rises (the coupling lemma does not apply)."""
    rng = np.random.default_rng(20261219)
    nchk = 0; worst = (1.0, None); nl_up = 0; nviol_spe = 0
    for t in range(4000):
        J = int(rng.choice([1, 3, 5, 7, 9, 11, 15]))
        tau = float(rng.choice([0.0, 0.3, 0.8])); sig = float(rng.choice([0.3, 0.83, 2.0]))
        a = np.sort(rng.uniform(0, 1.5, 3)); a -= a[0]
        q = rng.normal(0, 1.2, 3)
        P = G.params(a=a, tau=tau, sigma=sig)
        W = G.win_matrix(q, P, J)
        if G.spe(W)[0] != (2, 1, 0): nviol_spe += 1
        for pos in G.ASSIGN:
            for i in range(3):
                for k in range(3):
                    if i == k or pos[i] >= pos[k]: continue
                    p2 = list(pos); p2[i], p2[k] = p2[k], p2[i]
                    d = W[IDX[tuple(p2)], i] - W[IDX[pos], i]
                    nchk += 1
                    if d < worst[0]: worst = (d, (J, tau, sig, a.round(3).tolist(), q.round(3).tolist(), LAB[pos], i, k))
                    if tau == 0.0:
                        l = 3 - i - k
                        pi0 = G.vote_probs(q, pos, P, np.zeros((1, 3)))[0]
                        pi1 = G.vote_probs(q, tuple(p2), P, np.zeros((1, 3)))[0]
                        if pi1[l] > pi0[l] + 1e-12: nl_up += 1
    print(f"random instances 4000, swap checks {nchk}")
    print(f"most negative change in the mover's win probability: {worst[0]:.3e} at {worst[1]}")
    print(f"SPE path differs from (last, middle, first): {nviol_spe}")
    print(f"tau=0 checks where the third act's per-judge vote probability rises: {nl_up}")
    # J=3, lowering one opponent alone (not a swap) can hurt: three-way tie goes to the better rank
    P = G.params(tau=0.0, sigma=0.5)
    q = np.array([-0.151, -0.182, 0.277]); q2 = q.copy(); q2[1] -= 1.283
    w0 = G.win_matrix(q, P, 3)[0, 0]; w1 = G.win_matrix(q2, P, 3)[0, 0]
    print(f"J=3, sigma=0.5, tau=0, q={q.tolist()}: lowering rank 2 by 1.283 changes rank 1's win prob {w0:.4f} -> {w1:.4f}")


def counter():
    J = 9
    # (a) quality-dependent effect: the last slot magnifies deviations from the finalists' mean
    show(G.win_matrix([0.0, 0.6, 0.4], G.params(lam=[0, 0, 1.0], a=[0, .05, .1]), J),
         "(a) lam=(0,0,1.0), a=(0,.05,.1), q=(0,0.6,0.4): rank 1 below the other finalists")
    show(G.win_matrix([0.6, 0.0, 0.4], G.params(lam=[0, 0, 1.0], a=[0, .05, .1]), J),
         "(a') same, q=(0.6,0,0.4): rank 2 weakest")
    # (b) contrast with the immediately preceding act, no level effect
    for g in (0.25, 0.5):
        for q in ([0.5, 0.25, 0.0], [1.0, 0.0, 0.0], [0.3, 0.3, -1.0]):
            show(G.win_matrix(q, G.params(gamma=g), J), f"(b) contrast gamma={g}, a=0, q={q}")
    show(G.win_matrix([1.0, 0.0, 0.0], G.params(gamma=0.5, a=[0, .1, .2]), J),
         "(b') contrast gamma=0.5 plus a=(0,.1,.2), q=(1,0,0)")
    # (c) dominant rank 1: differences negligible
    W = G.win_matrix([4.0, 0.0, -0.5], G.params(a=[0, .1, .2], tau=0.0, sigma=0.5), J)
    show(W, "(c) q=(4,0,-0.5), a=(0,.1,.2), sigma=0.5, tau=0")
    print(f"  max-min of P(r1 wins) over rank-1 slots: {W[:,0].max()-W[:,0].min():.3e}")
    # (d) carry-over prior proportional to first-round rank: equivalent to a quality shift
    show(G.win_matrix([0.0, 0.0, 0.0], G.params(prior=[.3, .15, 0], a=[0, .1, .2]), J),
         "(d) prior=(.3,.15,0), a=(0,.1,.2), equal qualities")


def signal():
    """Rank 1's best slot as a function of its own quality (others fixed at q2=0.3, q3=0).
    Under additive effects it does not depend on q1; with lam it does."""
    J = 9
    for name, P in (("additive a=(0,.1,.2)", G.params(a=[0, .1, .2])),
                    ("lam=(0,0,1.0), a=(0,.05,.1)", G.params(lam=[0, 0, 1.0], a=[0, .05, .1])),
                    ("contrast gamma=0.5, a=0", G.params(gamma=0.5))):
        print(name)
        for q1 in (-0.6, -0.3, 0.0, 0.15, 0.3, 0.6, 1.0, 2.0):
            W = G.win_matrix([q1, 0.3, 0.0], P, J)
            path, ind = G.spe(W)
            print(f"  q1={q1:+.2f}: rank-1 slot {path[0]+1}, path {LAB[path]}, P(r1 wins)={W[IDX[path],0]:.4f}")


def rules(N):
    """Field of 10 acts, q ~ N(0,1).  First round: score = q + tau*c + sigma*mean of J judges' noise;
    the top 3 by score are the finalists, ranked by score.  Final as in game.py (fresh noise)."""
    rng = np.random.default_rng(4242)
    mechs = [("no order effect", G.params()),
             ("additive a=(0,.1,.2)", G.params(a=[0, .1, .2])),
             ("additive a=(0,.25,.5)", G.params(a=[0, .25, .5])),
             ("contrast gamma=0.5", G.params(gamma=0.5)),
             ("lam=(0,0,1.0), a=(0,.05,.1)", G.params(lam=[0, 0, 1.0], a=[0, .05, .1]))]
    draws = []
    for t in range(N):
        q = rng.normal(0, 1, 10); c = rng.normal(0, 1, 10); e = rng.normal(0, 1, (9, 10))
        draws.append((q, c, e))
    for J in (7, 9):
        for name, P in mechs:
            acc = {r: np.zeros(4) for r in ("choice", "lottery", "fixed", "reverse")}
            for q, c, e in draws:
                s1 = q + 0.5 * c + 0.83 * e[:J].mean(0)
                top = np.argsort(-s1)[:3]
                qf = q[top]
                W = G.win_matrix(qf, P, J)
                bestf = int(np.argmax(qf)); best_is_fin = int(np.argmax(q)) in top
                rows = {"choice": W[IDX[G.spe(W)[0]]], "lottery": W.mean(0), "fixed": W[IDX[(2, 1, 0)]],
                        "reverse": W[IDX[G.spe(W, order=(2, 1, 0))[0]]]}
                for r, w in rows.items():
                    acc[r] += [w[bestf], w[bestf] * best_is_fin, w[0], float(bestf == 0)]
            print(f"J={J} {name}  N={N}")
            for r in acc:
                m = acc[r] / N
                print(f"  {r:8s} P(best finalist wins)={m[0]:.4f}  P(best of field wins)={m[1]:.4f}  P(rank-1 finalist wins)={m[2]:.4f}")
            print(f"  P(rank-1 finalist is the best finalist)={acc['choice'][3]/N:.4f}")


def ci():
    from scipy.stats import beta
    print(f"exact (Clopper-Pearson) 95% interval for 1 of 15: {beta.ppf(0.025,1,15):.4f} - {beta.ppf(0.975,2,14):.4f}")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "rules": rules(int(sys.argv[2]) if len(sys.argv) > 2 else 4000)
    else: globals()[cmd]()
