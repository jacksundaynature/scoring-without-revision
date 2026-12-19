"""Running orders as vertices of the permutohedron; the map order -> advancing top-3 set.

Conventions.
  A running order is a sequence w = (w_1..w_n): w_k is the act at position k (acts 0..n-1).
  The vertex of the permutohedron Pi_n is x = w^{-1}: x_i = position of act i (1-based), so
  Pi_n = conv{x}.  Two vertices are adjacent iff they differ by exchanging the acts at
  positions k and k+1 (an adjacent transposition acting on positions); the edge has label k.
  Orders are indexed by their lexicographic rank (itertools.permutations order).

One "instance" = one draw of all random inputs of m1order.py (a copy of scripts/order/m1order.py),
attached to ACTS, not positions: quality q, common noise c, per-judge noise e, tie-break u.
Judge and contest effects (b, nu, zeta, d) are order-free.  For each order w the panel scores
are simulated, the totals T plus 0.5*u (random tie-break attached to the act; R0 has no ties)
are ranked, and the advancing set S(w) is stored as a bitmask.

Statistics per instance:
  bnd[k]   fraction of edges with label k whose endpoints have different S (boundary edges);
  classes  number of distinct S values; comps = number of connected components of the
           subgraph of non-boundary edges; eff = exp(entropy) of the class-size distribution;
           big = largest class share;
  stable   fraction of vertices all of whose n-1 edges are non-boundary;
  truth    fraction of vertices with S = the true top 3 (by q).
usage: python3 perm_enum.py n n_instances mech_name [seed]
"""
import sys, json, itertools, time, math
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
import m1order as M

STEP = dict(eta_shape="step", eta_len=3)
MECH = {
    "R1": ("base", dict(rule="R1")),
    "R0step": ("anchor", dict(rule="R0", eta=1.5, **STEP)),
    "R1step": ("anchor", dict(rule="R1", eta=1.5, **STEP)),
    "R0lin": ("anchor", dict(rule="R0", eta=0.0)),          # linear penalty added via tadd (below)
    "R3": ("base", dict(rule="R3")),
    "R3step": ("anchor", dict(rule="R3", eta=1.5, **STEP)),
    "R3t05step2": ("anchor", dict(rule="R3", theta=0.5, eta=2.0, **STEP)),
    "HEAPb": ("base", dict(rule="HEAP", tie="block")),
    "R3discA": ("base", dict(rule="R3", disc="A", lam=1.0, spread=True)),
}
LIN_BETA = 0.3          # R0lin: penalty 0.3*(k-1) points per judge at position k


def params(name, n):
    base, over = MECH[name]
    p = dict(M.DEFAULT); p.update(json.load(open(f"calib_{base}.json"))); p.update(over); p["n"] = n
    return p


def all_orders(n):
    return np.array(list(itertools.permutations(range(n))), dtype=np.int8)


def lex_rank(P):
    n = P.shape[1]
    r = np.zeros(P.shape[0], np.int64)
    for k in range(n):
        c = (P[:, k + 1:] < P[:, k:k + 1]).sum(1)
        r += c * math.factorial(n - 1 - k)
    return r


def instance(n, J, seed):
    rng = np.random.default_rng(seed)
    return dict(q=rng.standard_normal(n), c=rng.standard_normal(n), e=rng.standard_normal((J, n)),
                b=rng.standard_normal(J), nu=rng.standard_normal(J), zeta=rng.standard_normal(),
                d=rng.standard_normal(), u=rng.random(n))


def advancing(p, I, W, name):
    """W: (B,n) orders. Returns bitmask (B,) of advancing acts."""
    B, n = W.shape
    J = p["J"]
    R = dict(q=I["q"][W], c=I["c"][W], e=I["e"][:, W].transpose(1, 0, 2),
             b=np.broadcast_to(I["b"], (B, J)), nu=np.broadcast_to(I["nu"], (B, J)),
             zeta=np.full(B, I["zeta"]), d=np.full(B, I["d"]), u=I["u"][W])
    if name == "R0lin":
        R["tadd"] = np.broadcast_to(-LIN_BETA * np.arange(n), (B, J, n))
    S = M.simulate(p, R)["S"]
    T = S.sum(1) + (0.0 if p["rule"] == "R0" else 0.5 * R["u"])
    top = np.argsort(-T, axis=1)[:, :3]
    acts = np.take_along_axis(W.astype(np.int64), top, 1)
    return (1 << acts).sum(1)


def run_instance(n, name, seed, W, chunk=100000):
    p = params(name, n)
    I = instance(n, p["J"], seed)
    N = W.shape[0]
    code = np.empty(N, np.int64)
    for s in range(0, N, chunk):
        code[s:s + chunk] = advancing(p, I, W[s:s + chunk], name)
    truth = int(sum(1 << a for a in np.argsort(-I["q"])[:3]))
    bnd = np.zeros(n - 1); stable = np.ones(N, bool)
    rows, cols = [], []
    for k in range(n - 1):
        Wk = W.copy(); Wk[:, [k, k + 1]] = Wk[:, [k + 1, k]]
        nb = lex_rank(Wk)
        diff = code != code[nb]
        bnd[k] = diff.mean()
        stable &= ~diff
        keep = (~diff) & (np.arange(N) < nb)
        rows.append(np.nonzero(keep)[0]); cols.append(nb[keep])
    rows = np.concatenate(rows); cols = np.concatenate(cols)
    G = coo_matrix((np.ones(len(rows), np.int8), (rows, cols)), shape=(N, N))
    comps, _ = connected_components(G, directed=False)
    vals, cnt = np.unique(code, return_counts=True)
    pr = cnt / N
    return dict(n=n, mech=name, seed=seed, bnd=bnd.tolist(), classes=len(vals), comps=int(comps),
                eff=float(np.exp(-(pr * np.log(pr)).sum())), big=float(pr.max()),
                stable=float(stable.mean()), truth=float((code == truth).mean()))


if __name__ == "__main__":
    n, K, name = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    seed0 = int(sys.argv[4]) if len(sys.argv) > 4 else 1000
    W = all_orders(n)
    t0 = time.time()
    for r in range(K):
        out = run_instance(n, name, seed0 + r, W)
        print(json.dumps(out), flush=True)
    print(f"# {name} n={n} K={K} time {time.time()-t0:.1f}s", file=sys.stderr)
