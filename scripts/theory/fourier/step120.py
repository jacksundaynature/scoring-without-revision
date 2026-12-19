#!/usr/bin/env python3
"""Step mechanism at n=10 (field E) through the 120 early-three subsets (Proposition F.5).

Under step (R1, anchor set, no learning, disclosure N, no revision) the law of the outcome is unchanged
by permuting positions within 1..3 and within 4..n, so f_i(pi) = g_i(S) with S the set of acts at
positions 1..3.  The map g -> f is an isometry (uniform measure) that carries the Johnson-scheme
components j = 0,1,2,3 of g onto the isotypic components (n), (n-1,1), (n-2,2), (n-3,3) of f; the
(n-2,1,1) component is exactly 0 and 'rest' is the j = 3 component.  For each subset every draw uses a
fresh uniformly random order within each block (this does not change the law under the hypothesis).
Unbiased: cross-products of independent replicates; jackknife over replicates with pooled ratios.
usage: python3 step120.py K M SEED > out/step120_n10_E.txt
"""
import sys, time, itertools
import numpy as np
import fourier as FO

n, m = 10, 3
subsets = list(itertools.combinations(range(n), m))
NS = len(subsets)
INC = np.zeros((NS, n));
for s, S in enumerate(subsets): INC[s, list(S)] = 1


def johnson_projectors():
    """orthogonal projectors (uniform measure on subsets) onto the j-th Johnson component, j=0..3."""
    Ps, prev = [], np.zeros((NS, NS))
    for j in range(m + 1):
        T = list(itertools.combinations(range(n), j))
        X = np.array([[1.0 if set(t) <= set(S) else 0.0 for t in T] for S in subsets])
        U, sv, _ = np.linalg.svd(X, full_matrices=False)
        U = U[:, sv > 1e-9 * sv[0]]
        Pcum = U @ U.T
        Ps.append(Pcum - prev); prev = Pcum
    return Ps


def main(K, Mdraw, seed):
    t0 = time.time()
    qual, types = FO.field("E", n)
    Ps = johnson_projectors()
    print(f"# step at n=10 field E via the {NS} early-three subsets (Prop. F.5); replicates {K}, draws per subset per replicate {Mdraw}, seed {seed}")
    print("component ranks j=0..3:", [int(round(np.trace(P))) for P in Ps])
    rng = np.random.default_rng(seed)
    G = np.zeros((K, NS, n))
    for r in range(K):
        Ys = []
        for s, S in enumerate(subsets):
            late = [a for a in range(n) if a not in S]
            E = np.array(S)[np.argsort(rng.random((Mdraw, m)), axis=1)]
            L = np.array(late)[np.argsort(rng.random((Mdraw, n - m)), axis=1)]
            Ys.append(np.hstack([E, L]))
        P = np.vstack(Ys)
        Y = FO.simulate_acts(P, qual, types, "step", seed + 1000 + r)
        G[r] = Y.reshape(NS, Mdraw, n).mean(1)
    inS = INC.astype(bool)

    def stats(r, t):
        g1, g2 = G[r], G[t]
        m1, m2 = g1.mean(0), g2.mean(0)
        out = {"total": (g1 * g2).mean(0) - m1 * m2, "mean": (m1 + m2) / 2,
               "noise": ((g1 - g2) ** 2).mean(0) / 2}
        c = [(P @ g1 * (P @ g2)).mean(0) for P in Ps]          # Johnson components (no centring needed for j >= 1)
        in1 = np.array([g1[inS[:, i], i].mean() for i in range(n)]); out1 = np.array([g1[~inS[:, i], i].mean() for i in range(n)])
        in2 = np.array([g2[inS[:, i], i].mean() for i in range(n)]); out2 = np.array([g2[~inS[:, i], i].mean() for i in range(n)])
        out["alpha"] = m / n * (in1 - m1) * (in2 - m2) + (n - m) / n * (out1 - m1) * (out2 - m2)
        out["(n-1,1)"] = c[1]; out["(n-2,2)"] = c[2]; out["(n-2,1,1)"] = np.zeros(n); out["rest"] = c[3]
        return out

    pairs = [(r, t) for r in range(K) for t in range(K) if r < t]
    allst = {pr: stats(*pr) for pr in pairs}
    keys = list(allst[pairs[0]].keys())
    est = {k: np.mean([allst[pr][k] for pr in pairs], 0) for k in keys}
    jkl = [{k: np.mean([allst[pr][k] for pr in pairs if j not in pr], 0) for k in keys} for j in range(K)]
    se = {k: np.sqrt((K - 1) / K * ((np.array([d[k] for d in jkl]) - np.mean([d[k] for d in jkl], 0)) ** 2).sum(0)) for k in keys}
    print("note: (n-2,1,1) is identically 0 here by Proposition F.5 (not estimated); 'rest' is the (n-3,3) component")
    FO.print_table("step", est, se, n, jkl)
    print(f"(elapsed {time.time()-t0:.0f}s)")


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]))
