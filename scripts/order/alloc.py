"""Section 12.16: allocation of a fixed number of scorings B = n * J0 to judges.

Each act is scored exactly J0 times. A design is a list of M blocks (judges), each a set of r acts
(M r = B). Each judge scores only the acts of its block, in running order, sequentially, irrevocably,
with the engine of m1order.py (disclosure N; the judge's "first act", "earlier acts", consistency
constraints and HEAP heaps all refer to the judge's own sequence).  The engine is called once per
(design, mechanism) with J = M judges and n = r acts per judge, using the R["X"] hook (perceptions of
the acts each judge sees, in its own order) and R["tadd"] (penalty attached to running positions).

Design types (points 0..9 of a base design are mapped to running positions; "relabel" = a uniform
random permutation per contest):
  complete     M = J0 judges, r = 10
  balanced     BIBD found by local search (verified pairwise concurrence constant), or, when no BIBD
               with these parameters exists, the best near-balanced design found; random relabeling
  random       pool of 50 random equireplicate designs (no balancing); random relabeling
  blocks       consecutive running positions {1..r}, {r+1..2r}, ...; J0 judges per block (r | 10)
  windows      cyclic windows of r consecutive positions, J0/r judges per start (r | J0)
  single       r = 1 (each judge scores one act)
Penalty interpretations: "own" = step eta on the judge's own first 3 acts (engine eta);
                         "contest" = step eta on running positions 1-3 (via tadd).
Aggregation: raw mean; centred within judge (r >= 2); least squares act + judge effects (connected
designs); Borda within judge (r >= 2; identical in ranking to the net pairwise win rate); Bradley-Terry
on within-judge comparisons (MM algorithm, 0.1 pseudo-wins against each other act seen with it).
Selection: top 3 by the aggregate, ties broken by the act-level u.
usage: python3 alloc.py [N] [seed]
"""
import sys, json, time, itertools
import warnings
import numpy as np
import m1order as M

# numpy 2.0 with Apple Accelerate emits spurious floating-point warnings in matmul; results are checked
# finite below (np.isfinite assertion) and the LS map was checked against numpy.linalg.lstsq.
warnings.filterwarnings("ignore", message=".*encountered in matmul")

N = int(sys.argv[1]) if len(sys.argv) > 1 else 40000
SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 2851601
BATCH = min(20000, N)
n = 10
STEP = dict(eta_shape="step", eta_len=3)
MECH = [("R1", "base", dict(rule="R1"), 0.0),
        ("R3 base", "base", dict(rule="R3"), 0.0),
        ("R1 + own step 1.5", "anchor", dict(rule="R1", eta=1.5, **STEP), 0.0),
        ("R1 + contest step 1.5", "anchor", dict(rule="R1", eta=0.0), 1.5),
        ("R3 th.5 + own step 2", "anchor", dict(rule="R3", theta=0.5, eta=2.0, **STEP), 0.0),
        ("R3 th.5 + contest step 2", "anchor", dict(rule="R3", theta=0.5, eta=0.0), 2.0),
        ("HEAP-b", "base", dict(rule="HEAP", tie="block"), 0.0)]
AGG = ["raw", "centred", "LS", "Borda", "BT"]


def load(name):
    p = dict(M.DEFAULT); p.update(json.load(open(f"calib_{name}.json"))); return p


# ---------------- designs ----------------
def concurrence(D):
    L = np.zeros((n, n), int)
    for b in D:
        for a, c in itertools.combinations(b, 2):
            L[a, c] += 1; L[c, a] += 1
    return L


def random_equireplicate(J0, r, rng):
    """Random design: M = n J0 / r blocks of r distinct points, each point J0 times."""
    Mn = n * J0 // r
    while True:
        slots = np.repeat(np.arange(n), J0); rng.shuffle(slots)
        D = slots.reshape(Mn, r).copy()
        for _ in range(10000):
            bad = [i for i in range(Mn) if len(set(D[i])) < r]
            if not bad:
                return [tuple(sorted(b)) for b in D]
            i = bad[0]; vals, cnt = np.unique(D[i], return_counts=True); dup = vals[cnt > 1][0]
            si = np.where(D[i] == dup)[0][0]
            j = rng.integers(Mn); sj = rng.integers(r)
            if D[j, sj] not in D[i] and dup not in D[j]:
                D[i, si], D[j, sj] = D[j, sj], D[i, si]


def balanced(J0, r, rng, iters=200000):
    """Local search for a design with pairwise concurrences as equal as possible."""
    D = [list(b) for b in random_equireplicate(J0, r, rng)]
    Mn = len(D)
    lam = J0 * (r - 1) / (n - 1)
    def cost(L):
        iu = np.triu_indices(n, 1)
        return float(((L[iu] - lam) ** 2).sum())
    L = concurrence(D); c = cost(L)
    best = (c, [list(b) for b in D])
    for it in range(iters):
        i, j = rng.integers(Mn, size=2)
        if i == j: continue
        si, sj = rng.integers(r, size=2)
        a, b = D[i][si], D[j][sj]
        if a == b or b in D[i] or a in D[j]: continue
        # update concurrence
        for x in D[i]:
            if x != a: L[a, x] -= 1; L[x, a] -= 1; L[b, x] += 1; L[x, b] += 1
        for x in D[j]:
            if x != b: L[b, x] -= 1; L[x, b] -= 1; L[a, x] += 1; L[x, a] += 1
        c2 = cost(L)
        if c2 <= c or rng.random() < 0.001:
            D[i][si], D[j][sj] = b, a; c = c2
            if c < best[0]:
                best = (c, [list(bb) for bb in D])
                if c < 1e-9 or (lam != int(lam) and c <= best_possible(lam)):
                    break
        else:
            for x in D[i]:
                if x != a: L[a, x] += 1; L[x, a] += 1; L[b, x] -= 1; L[x, b] -= 1
            for x in D[j]:
                if x != b: L[b, x] += 1; L[x, b] += 1; L[a, x] -= 1; L[x, a] -= 1
    return [tuple(sorted(b)) for b in best[1]], best[0]


def best_possible(lam):
    """Minimum of sum (L - lam)^2 over the 45 pairs when the sum of L is fixed and L integer."""
    tot = round(lam * 45); lo = int(np.floor(lam)); hi_n = tot - 45 * lo
    return hi_n * (lo + 1 - lam) ** 2 + (45 - hi_n) * (lo - lam) ** 2


def make_designs(J0, rng):
    out = {}
    out["complete r=10"] = ([[tuple(range(n))] * J0], False, 10)
    for r in range(1, 10):
        if (n * J0) % r: continue
        if r == 1:
            out["single r=1"] = ([[(k,) for k in range(n) for _ in range(J0)]], True, 1)
            continue
        D, c = balanced(J0, r, rng)
        L = concurrence(D); iu = np.triu_indices(n, 1)
        tag = "BIBD" if c < 1e-9 else "near-bal."
        out[f"balanced r={r}"] = ([D], True, r)
        out[f"balanced r={r}"] += (dict(type=tag, lam_min=int(L[iu].min()), lam_max=int(L[iu].max()), blocks=D),)
        out[f"random r={r}"] = ([random_equireplicate(J0, r, rng) for _ in range(50)], True, r)
        if n % r == 0:
            out[f"blocks r={r}"] = ([[tuple(range(s, s + r)) for s in range(0, n, r) for _ in range(J0)]], False, r)
        if J0 % r == 0 and r < n:
            out[f"windows r={r}"] = ([[tuple(sorted((s + i) % n for i in range(r))) for s in range(n) for _ in range(J0 // r)]], False, r)
    return out


# ---------------- aggregation ----------------
def ls_matrix(D):
    """Rows: act-effect estimates (10) as linear maps of the score vector ordered by (block, slot)."""
    Mn, r = len(D), len(D[0])
    X = np.zeros((Mn * r, n + Mn))
    for j, b in enumerate(D):
        for s, a in enumerate(b):
            X[j * r + s, a] = 1; X[j * r + s, n + j] = 1
    return np.linalg.pinv(X)[:n]


def aggregate(Sp, pts, D_id, Ws, r, agg, rng_u):
    """Sp (N,M,r) scores in block-slot order of points pts (N,M,r) (design point ids);
    returns estimates per design point (N, n)."""
    Nn, Mn, _ = Sp.shape
    rows = np.arange(Nn)[:, None, None]
    est = np.zeros((Nn, n)); cnt = np.zeros((Nn, n))
    if agg in ("raw", "centred"):
        v = Sp if agg == "raw" else Sp - Sp.mean(-1, keepdims=True)
        np.add.at(est, (np.broadcast_to(rows, pts.shape), pts), v)
        np.add.at(cnt, (np.broadcast_to(rows, pts.shape), pts), 1)
        return est / cnt
    if agg == "LS":
        for d, W in enumerate(Ws):
            m = D_id == d
            if m.any():
                est[m] = Sp[m].reshape(m.sum(), -1) @ W.T
        return est
    # within-judge comparisons
    gt = (Sp[:, :, :, None] > Sp[:, :, None, :]).astype(float) + 0.5 * (Sp[:, :, :, None] == Sp[:, :, None, :])
    eye = np.eye(r, dtype=bool)
    gt[:, :, eye] = 0.0
    if agg == "Borda":
        v = gt.sum(-1) / (r - 1)
        np.add.at(est, (np.broadcast_to(rows, pts.shape), pts), v)
        np.add.at(cnt, (np.broadcast_to(rows, pts.shape), pts), 1)
        return est / cnt
    # Bradley-Terry: wins matrix W[a,b] = wins of a over b, nij = comparisons
    Wm = np.zeros((Nn, n, n)); Nij = np.zeros((Nn, n, n))
    pa = np.broadcast_to(pts[:, :, :, None], gt.shape); pb = np.broadcast_to(pts[:, :, None, :], gt.shape)
    rr = np.broadcast_to(np.arange(Nn)[:, None, None, None], gt.shape)
    off = ~np.broadcast_to(eye, gt.shape)
    np.add.at(Wm, (rr[off], pa[off], pb[off]), gt[off])
    np.add.at(Nij, (rr[off], pa[off], pb[off]), 1.0)
    pc = (Nij > 0) * 0.1
    Wm = Wm + pc; Nij = Nij + 2 * pc
    w = Wm.sum(-1)
    pp = np.ones((Nn, n))
    for _ in range(200):
        den = (Nij / (pp[:, :, None] + pp[:, None, :])).sum(-1)
        pp = w / den; pp = pp / pp.mean(1, keepdims=True)
    return np.log(pp)


# ---------------- one configuration ----------------
def run(p, cpen, J0, design, seed):
    bases, relabel, r = design[0], design[1], design[2]
    g = np.random.default_rng(seed + 5)
    R = M.draw(BATCH, n, 1, seed)          # q, c, u by running position (same draws for every design)
    q, c, u = R["q"], R["c"], R["u"]
    Mn = len(bases[0])
    D_id = g.integers(len(bases), size=BATCH)
    perm = np.argsort(g.random((BATCH, n)), axis=1) if relabel else np.tile(np.arange(n), (BATCH, 1))  # point -> position
    pts = np.stack([np.array(b) for b in bases])[D_id]                 # (N, M, r) points
    pos = np.take_along_axis(perm[:, None, :].repeat(Mn, 1), pts, axis=2)   # running positions
    o = np.argsort(pos, axis=2)                                          # own order = running order
    pos = np.take_along_axis(pos, o, 2); pts = np.take_along_axis(pts, o, 2)
    e = g.standard_normal((BATCH, Mn, r)); b = g.standard_normal((BATCH, Mn)); nu = g.standard_normal((BATCH, Mn))
    rows = np.arange(BATCH)[:, None, None]
    X = q[rows, pos] + p["tau"] * c[rows, pos] + p["sigma"] * e
    pj = dict(p); pj.update(n=r, J=Mn)
    Rj = dict(q=np.zeros((BATCH, r)), c=np.zeros((BATCH, r)), e=e, b=b, nu=nu, zeta=R["zeta"],
              d=np.zeros(BATCH), u=np.zeros((BATCH, r)), v=np.zeros((BATCH, Mn, r)), X=X)
    if cpen > 0:
        Rj["tadd"] = -cpen * (pos < 3)
    S = M.simulate(pj, Rj)["S"]
    S_base = np.empty_like(S); np.put_along_axis(S_base, o, S, axis=2)   # back to base-design slot order
    Ws = [ls_matrix(D) for D in bases] if r >= 2 else None
    tr = np.argsort(np.argsort(-q, axis=1), axis=1) + 1
    top = tr <= 3
    res = {}
    for agg in AGG:
        if r == 1 and agg != "raw":
            continue
        est_pt = aggregate(S_base if agg == "LS" else S, pts, D_id, Ws, r, agg, None)
        assert np.isfinite(est_pt).all(), (agg, design[2])
        est = np.zeros((BATCH, n)); np.put_along_axis(est, perm, est_pt, axis=1)   # by running position
        key = est + 1e-7 * u
        order = np.argsort(-key, axis=1)
        adv = np.zeros((BATCH, n), bool); np.put_along_axis(adv, order[:, :3], True, axis=1)
        r_ = np.arange(BATCH)
        tie = np.abs(est[r_, order[:, 2]] - est[r_, order[:, 3]]) < 1e-9
        loss = (q * top).sum(1) - (q * adv).sum(1)
        m = dict(exact=(((adv == top).all(1)).sum(), BATCH), top3adv=((adv & top).sum(), 3 * BATCH),
                 loss=(loss.sum(), BATCH), tie=(tie.sum(), BATCH),
                 pi1=(adv[:, 0].sum(), BATCH), pi10=(adv[:, 9].sum(), BATCH))
        for k in range(n):
            m[f"pi_{k}"] = (adv[:, k].sum(), BATCH)
        for rk in (3, 4):
            for k in (0, 9):
                mm = tr[:, k] == rk
                m[f"P{rk}_{k}"] = (adv[mm, k].sum(), mm.sum())
        res[agg] = m
    return res


if __name__ == "__main__":
    t0 = time.time()
    rng = np.random.default_rng(SEED + 99)
    out = {}; dinfo = {}
    for J0 in (7, 9):
        designs = make_designs(J0, rng)
        for name, dsg in designs.items():
            if len(dsg) > 3:
                dinfo[f"J0={J0} {name}"] = dsg[3]
                print(f"J0={J0} {name}: {dsg[3]['type']}, pair concurrence {dsg[3]['lam_min']}..{dsg[3]['lam_max']}", flush=True)
        for lab, base, kw, cpen in MECH:
            p = load(base); p.update(kw)
            for name, dsg in designs.items():
                acc = {}
                for bt in range(N // BATCH):
                    res = run(p, cpen, J0, dsg, SEED + 1000 * bt)
                    for agg, m in res.items():
                        a = acc.setdefault(agg, {})
                        for k, (x, nn) in m.items():
                            x0, n0 = a.get(k, (0.0, 0)); a[k] = (x0 + float(x), n0 + int(nn))
                for agg, a in acc.items():
                    v = {k: x / max(nn, 1) for k, (x, nn) in a.items()}
                    v["dadv"] = (v["P3_9"] - v["P3_0"] + v["P4_9"] - v["P4_0"]) / 2
                    out[f"J0={J0} | {lab} | {name} | {agg}"] = v
                best = max(acc, key=lambda a: acc[a]["exact"][0])
                print(f"J0={J0} | {lab} | {name}: best {best} exact {acc[best]['exact'][0]/acc[best]['exact'][1]:.4f}; "
                      f"elapsed {time.time()-t0:.0f}s", flush=True)
    json.dump(dict(results=out, designs=dinfo), open("out_alloc.json", "w"), default=int)
    print(f"N = {N} contests per cell, seed {SEED}; elapsed {time.time()-t0:.0f}s")
