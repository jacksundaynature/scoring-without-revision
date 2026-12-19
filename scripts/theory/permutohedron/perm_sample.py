"""Sampled version of perm_enum.py for n = 10: many instances, a few random vertices each.

For each instance (one draw attached to acts) V random orders are drawn uniformly; for each order the
advancing set is computed at the vertex and at its n-1 neighbours.  Reported per mechanism:
boundary fraction by edge label k, stable-vertex share, share of vertices where the true top 3 advance,
overall and for "close" instances (gap between the 3rd and 4th best qualities < 0.25 SD).
usage: python3 perm_sample.py n_instances V mech [seed]
"""
import sys, json
import numpy as np
import perm_enum as E

if __name__ == "__main__":
    K, V, name = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    seed0 = int(sys.argv[4]) if len(sys.argv) > 4 else 50000
    n = 10
    p = E.params(name, n)
    rng = np.random.default_rng(seed0)
    acc = {"all": [], "close": []}
    for r in range(K):
        I = E.instance(n, p["J"], seed0 + 1 + r)
        qs = np.sort(I["q"])[::-1]; close = qs[2] - qs[3] < 0.25
        W = np.array([rng.permutation(n) for _ in range(V)], dtype=np.int8)
        allW = [W]
        for k in range(n - 1):
            Wk = W.copy(); Wk[:, [k, k + 1]] = Wk[:, [k + 1, k]]; allW.append(Wk)
        code = E.advancing(p, I, np.concatenate(allW), name).reshape(n, V)
        diff = code[1:] != code[0][None, :]                       # (n-1, V)
        truth = int(sum(1 << a for a in np.argsort(-I["q"])[:3]))
        rec = np.concatenate([diff.mean(1), [(~diff.any(0)).mean(), (code[0] == truth).mean()]])
        acc["all"].append(rec)
        if close: acc["close"].append(rec)
    for key, L in acc.items():
        A = np.array(L); m = A.mean(0); se = A.std(0) / np.sqrt(len(A))
        print(json.dumps(dict(mech=name, subset=key, inst=len(A), bnd=m[:n - 1].round(4).tolist(),
                              bnd_se=se[:n - 1].round(4).tolist(), bnd_all=round(float(m[:n - 1].mean()), 4),
                              stable=round(float(m[n - 1]), 4), stable_se=round(float(se[n - 1]), 4),
                              truth=round(float(m[n]), 4), truth_se=round(float(se[n]), 4))), flush=True)
