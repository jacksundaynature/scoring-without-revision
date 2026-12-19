#!/usr/bin/env python3
"""n = 10: components estimated from first- and second-order marginals of random running orders.

For each mechanism: two independent halves A, B of uniformly random orders (one simulated contest per
order) give unbiased estimates b_A, b_B of b = E[f_i(pi) X(pi)] for the ordered-pair indicator
columns X (8100); |P_U f|^2 = b' G_U^+ b with the exact Gram matrix G_U (gram.py), estimated without
noise bias by b_A' G^+ b_B.  E[f_i^2] is estimated from a third set of orders, each simulated twice
with independent noise.  SE: jackknife over G groups (default 16; group j removed from A, B and the paired set),
with pooled sums and ratios recomputed in every deletion.
usage: python3 sampled.py FIELD MECHS S_half S_pair M_pair SEED [GROUPS]
"""
import sys, time, math, warnings
warnings.filterwarnings('ignore', message='.*encountered in matmul')
import numpy as np
import gram
import fourier as FO

N_ACT = 10


def accumulate(P, Y, n):
    """b (n_acts, C) sums of Y_i * X_col over orders; columns ordered (a,b,k,l) as gram._ord_arrays."""
    S = len(P)
    pos = np.argsort(P, axis=1)
    a_idx, b_idx = np.array([(a, b) for a in range(n) for b in range(n) if a != b]).T
    # column index of ordered (a,b,k,l) in gram.columns order: a, b(!=a), k, l(!=k)
    def colidx(a, b, k, l):
        bb = b - (b > a); ll = l - (l > k)
        return ((a * (n - 1) + bb) * n + k) * (n - 1) + ll
    C = n * n * (n - 1) * (n - 1)
    out = np.zeros((n, C))
    for c0 in range(0, S, 100000):
        ps = pos[c0:c0 + 100000]
        idx = colidx(a_idx[None, :], b_idx[None, :], ps[:, a_idx], ps[:, b_idx]).ravel()
        for i in range(n):
            w = np.repeat(Y[c0:c0 + 100000, i], len(a_idx))
            out[i] += np.bincount(idx, weights=w, minlength=C)
    return out


def own_pos(P, Y, n):
    pos = np.argsort(P, axis=1)
    s = np.zeros((n, n)); c = np.zeros((n, n))
    for i in range(n):
        np.add.at(s[i], pos[:, i], Y[:, i]); np.add.at(c[i], pos[:, i], 1)
    return s, c


def main():
    fname = sys.argv[1]; mechs = sys.argv[2].split(","); SH = int(sys.argv[3]); SP = int(sys.argv[4]); MP = int(sys.argv[5]); seed = int(sys.argv[6])
    n = N_ACT; G5 = int(sys.argv[7]) if len(sys.argv) > 7 else 16
    t0 = time.time()
    Gsa = gram.gram_sa(n); C2 = Gsa.shape[0] // 2
    Wo, ro = gram.pinv_factor(Gsa)                      # U2o: sym + anti pair columns
    Wu, ru = gram.pinv_factor(Gsa[:C2, :C2].copy())     # U2u: sym columns
    del Gsa
    fc = gram.columns(n, "first")
    Gf = np.array([[gram.prob([c1[0], c2[0]], n) for c2 in fc] for c1 in fc])
    Wf, rf = gram.pinv_factor(Gf)
    Tf = gram.transform(n, "first")                     # first columns as sums of ordered columns
    print(f"# sampled n={n} field={fname}; ranks U1={rf} U2u={ru} U2o={ro}; orders per half {SH}, paired orders {SP} x {MP} draws x 2, "
          f"{G5} jackknife groups, seed {seed}  (Gram {time.time()-t0:.0f}s)")
    qual, types = FO.field(fname, n)
    print(f"qualities {np.round(qual, 3).tolist()} types {types.tolist()}")
    rng = np.random.default_rng(seed)
    for mi, name in enumerate(mechs):
        t1 = time.time()
        grp = {}
        for g in range(G5):
            d = {}
            for h in ("A", "B"):
                P = np.argsort(rng.random((SH // G5, n)), axis=1)
                Y = FO.simulate_acts(P, qual, types, name, seed + 7919 * mi + 31 * g + (h == "B"))
                d[h] = accumulate(P, Y, n) / (SH // G5)
                d[h + "op"] = own_pos(P, Y, n)
                d[h + "m"] = Y.mean(0)
            P = np.argsort(rng.random((SP // G5, n)), axis=1)
            big = np.repeat(P, MP, axis=0)
            f1 = FO.simulate_acts(big, qual, types, name, seed + 7919 * mi + 31 * g + 2).reshape(-1, MP, n).mean(1)
            f2 = FO.simulate_acts(big, qual, types, name, seed + 7919 * mi + 31 * g + 3).reshape(-1, MP, n).mean(1)
            d["f12"] = (f1 * f2).sum(0); d["f1"] = f1.sum(0); d["f2"] = f2.sum(0); d["S"] = len(P)
            grp[g] = d

        def est(gs):
            bA = np.mean([grp[g]["A"] for g in gs], 0); bB = np.mean([grp[g]["B"] for g in gs], 0)
            mA = np.mean([grp[g]["Am"] for g in gs], 0); mB = np.mean([grp[g]["Bm"] for g in gs], 0)
            Sp = sum(grp[g]["S"] for g in gs)
            s12 = sum(grp[g]["f12"] for g in gs); s1 = sum(grp[g]["f1"] for g in gs); s2 = sum(grp[g]["f2"] for g in gs)
            tot = (s12 - s1 * s2 / Sp) / (Sp - 1)            # unbiased Var_pi f_i (U-statistic)
            sA_, sB_ = gram.to_sa(bA, n), gram.to_sa(bB, n)
            q = lambda W, x, y: ((W.T @ x.T) * (W.T @ y.T)).sum(0)
            p1 = q(Wf, bA @ Tf.T, bB @ Tf.T); pu = q(Wu, sA_[:, :C2], sB_[:, :C2]); po = q(Wo, sA_, sB_)
            sA = sum(grp[g]["Aop"][0] for g in gs); cA = sum(grp[g]["Aop"][1] for g in gs)
            sB = sum(grp[g]["Bop"][0] for g in gs); cB = sum(grp[g]["Bop"][1] for g in gs)
            oA = np.array([sA[i, :] / cA[i, :] for i in range(n)]); oB = np.array([sB[i, :] / cB[i, :] for i in range(n)])
            alpha = ((oA - mA[:, None]) * (oB - mB[:, None])).mean(1)
            return {"total": tot, "alpha": alpha, "(n-1,1)": p1 - mA * mB, "(n-2,2)": pu - p1,
                    "(n-2,1,1)": po - pu, "rest": tot + mA * mB - po, "mean": (mA + mB) / 2, "noise": np.zeros(n)}
        full = est(range(G5))
        jk = [est([g for g in range(G5) if g != j]) for j in range(G5)]
        se = {k: np.sqrt((G5 - 1) / G5 * ((np.array([x[k] for x in jk]) - np.mean([x[k] for x in jk], 0)) ** 2).sum(0)) for k in full}
        FO.print_table(name, full, se, n, jk)
        print(f"({time.time()-t1:.0f}s)", flush=True)


if __name__ == "__main__":
    main()
