#!/usr/bin/env python3
"""Which (pair of acts, pair of positions) carry the second-order part?  n=7, field Talt, all 5040 orders.

For act i and an ordered cell (a, b; k, l) (a, b != each other; i may equal a), the second-order
residual is
    R_i(a,b;k,l) = E[f_i | pi(a)=k, pi(b)=l] - E[(P_U1 f_i) | pi(a)=k, pi(b)=l],
the part of the pair-conditional mean not explained by additive position effects (Proposition 1).
Unbiased for R^2 via two independent replicates (R from replicate 1 times R from replicate 2).
Reported: the share of sum_cells R^2 carried by cells with |k-l| = 1 (adjacent positions), against the
share of such cells (2/7 of position pairs), for cells with a = i (the focal act itself) and a, b != i;
and the ten largest cells for the act with the largest second-order variance.
usage: python3 cells.py MECHS M_per seed [K] > out/cells_n7_Talt.txt
"""
import sys, time
import numpy as np
import fourier as FO

n = 7
P, pos, Q = FO.bases(n)
qual, types = FO.field("Talt", n)
S = len(P)


def first_order_fit(f):
    """P_U1 f at every order, via Proposition 1."""
    mu = f.mean()
    M = np.array([[f[pos[:, a] == k].mean() for k in range(n)] for a in range(n)])
    C = M - mu
    return mu + (n - 1) / n * C[np.arange(n)[None, :], pos].sum(1)


def residual_cells(f):
    g = f - first_order_fit(f)
    R = np.zeros((n, n, n, n))
    for a in range(n):
        for b in range(n):
            if a == b: continue
            key = pos[:, a] * n + pos[:, b]
            s = np.bincount(key, weights=g, minlength=n * n); c = np.bincount(key, minlength=n * n)
            R[a, b] = (s / np.maximum(c, 1)).reshape(n, n)
    return R


def main(mechs, M_per, seed, K=4):
    print(f"# cells v2: n=7 field Talt, types {types.tolist()}, {M_per} draws per order per replicate, {K} replicates, seed {seed}")
    print("# second-order cell mass = sum over cells of R^2, estimated without bias by averaging R_r * R_t over replicate pairs r<t;")
    print("# pooled over ALL acts without selection; adjacent share = adjacent mass / all mass; SE by delete-one-replicate jackknife")
    print("# (the ratio is recomputed in each deletion).  The share is a descriptive conditional-cell quantity, not a Plancherel allocation.")
    kk = np.abs(np.arange(n)[:, None] - np.arange(n)[None, :])
    adj = (kk == 1)
    base = adj.sum() / (n * (n - 1))
    print(f"# baseline: adjacent ordered position pairs {adj.sum()}/{n*(n-1)} = {base:.4f}")
    print("| mechanism | pairs | mass (sum over acts) | adjacent share | SE | ratio to baseline |")
    print("|---|---|---|---|---|---|")
    for mi, name in enumerate(mechs):
        t0 = time.time()
        F = []
        for r in range(K):
            big = np.repeat(P, M_per, axis=0)
            Y = np.concatenate([FO.simulate_acts(big[c:c + 400000], qual, types, name, seed + 1000 * mi + 100 * r + c // 400000)
                                for c in range(0, len(big), 400000)])
            F.append(Y.reshape(S, M_per, n).mean(1))
        np.savez_compressed(f"out/F_n7_Talt_{name}.npz", F=np.array(F))
        # per replicate pair: [own_all, own_adj, oth_all, oth_adj] summed over acts
        Rs = [[residual_cells(F[r][:, i]) for i in range(n)] for r in range(K)]
        mask = [np.arange(n) != i for i in range(n)]
        def masses(r, t):
            v = np.zeros(4)
            for i in range(n):
                RR = Rs[r][i] * Rs[t][i]
                v[0] += RR[i].sum(); v[1] += (RR[i] * adj[None]).sum()
                o = RR[mask[i]][:, mask[i]]
                v[2] += o.sum(); v[3] += (o * adj[None, None]).sum()
            return v
        pairs = [(r, t) for r in range(K) for t in range(K) if r < t]
        mv = {pr: masses(*pr) for pr in pairs}
        full = np.mean([mv[p] for p in pairs], 0)
        jk = [np.mean([mv[p] for p in pairs if j not in p], 0) for j in range(K)]
        for lab, a, b in (("containing the act", 0, 1), ("two other acts", 2, 3)):
            sh = full[b] / full[a]
            js = np.array([x[b] / x[a] for x in jk])
            se = np.sqrt((K - 1) / K * ((js - js.mean()) ** 2).sum())
            print(f"| {name} | {lab} | {full[a]:.4e} | {sh:.3f} | {se:.3f} | {sh/base:.2f} |", flush=True)


if __name__ == "__main__":
    main(sys.argv[1].split(","), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]) if len(sys.argv) > 4 else 4)
