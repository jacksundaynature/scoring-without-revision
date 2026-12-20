"""Comparison of three permutation references for the pooled beta_J (revision 2 diagnostic; not used for inference
except the joint-column reference, which context.py uses).  Usage: python3 -I context/check_perm.py data context/out
 (a) v1: each judge's residual row permuted independently (residuals not recomputed)  -- withdrawn;
 (b) each judge's raw score row permuted independently, then everything recomputed;
 (c) joint permutation of the act columns drawn by lot, everything recomputed (context.py).
Output: out/ctx_perm_variants.csv."""
import csv
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import context as C  # noqa: E402
import numpy as np  # noqa: E402

B = 10000


def main():
    d, o = sys.argv[1], sys.argv[2]
    data = C.load(d)
    years = sorted(data)
    rng = np.random.default_rng(20261250)
    obs = [sum(C.parts(data[y], C.fixed_last(y))[i] for y in years) for i in range(4)]
    bJ = obs[0] / obs[1]
    acc = {k: [0, 0] for k in "abc"}
    raw_corr = []
    for y in years:
        X = data[y]
        J, n = X.shape
        # (a)
        m = X.mean(-1, keepdims=True)
        Z = (X - m) / X.std(-1, keepdims=True)
        R = Z - Z.mean(0)[None, :]
        idx = np.argsort(rng.random((B, J, n)), axis=-1)
        Rp = np.take_along_axis(np.broadcast_to(R, (B, J, n)), idx, -1)
        acc["a"][0] = acc["a"][0] + (Rp[..., 1:] * Rp[..., :-1]).sum((-1, -2))
        acc["a"][1] = acc["a"][1] + (Rp[..., :-1] ** 2).sum((-1, -2))
        # (b)
        idx = np.argsort(rng.random((B, J, n)), axis=-1)
        Xb = np.take_along_axis(np.broadcast_to(X, (B, J, n)), idx, -1)
        pb = C.parts(Xb, C.fixed_last(y))
        acc["b"][0] = acc["b"][0] + pb[0]
        acc["b"][1] = acc["b"][1] + pb[1]
        Zb = (Xb - Xb.mean(-1, keepdims=True)) / Xb.std(-1, keepdims=True)
        raw_corr.append(((Zb[:, :, None, :] * Zb[:, None, :, :]).mean(-1)[:, np.triu_indices(J, 1)[0], np.triu_indices(J, 1)[1]]).mean())
        # (c)
        pc = C.perm_parts(X, C.fixed_last(y), rng, B)
        acc["c"][0] = acc["c"][0] + pc[0]
        acc["c"][1] = acc["c"][1] + pc[1]
    obs_corr = np.mean([((lambda Z: (Z @ Z.T / Z.shape[1])[np.triu_indices(Z.shape[0], 1)].mean())((data[y] - data[y].mean(-1, keepdims=True)) / data[y].std(-1, keepdims=True))) for y in years])
    rows = []
    for k, name in (("a", "v1 independent residual rows (withdrawn)"), ("b", "independent raw score rows, recomputed"), ("c", "joint act columns drawn by lot, recomputed")):
        v = acc[k][0] / acc[k][1]
        rows.append(dict(reference=name, mean=f"{v.mean():.4f}", sd=f"{v.std():.4f}", p_two_sided=f"{C.pval_two(bJ, v):.4f}"))
    rows.append(dict(reference="mean inter-judge correlation: observed / under (b)", mean=f"{obs_corr:.4f}", sd=f"{np.mean(raw_corr):.4f}", p_two_sided=""))
    with open(os.path.join(o, "ctx_perm_variants.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    for r in rows:
        print(r)


if __name__ == "__main__":
    main()
