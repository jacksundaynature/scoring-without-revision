#!/usr/bin/env python3
"""Fourier (isotypic) decomposition of advancement probabilities over running orders.

f_i(pi) = P(act i is in the top 3 | running order pi), averaged over all other randomness of the
scoring model of section 12 (m1order.py, style.py; copied here unchanged).
Convention: pi(a) = position of act a; P[s, k] = act at position k (0-based).

Components of L^2(S_n) (uniform measure), via spans of indicator functions:
  U0  = constants                                     = isotypic (n)
  U1  = span{1[pi(a)=k]}                              = (n) + (n-1,1)
  U2u = span{1[{pi(a),pi(b)}={k,l}]}                  = U1 + (n-2,2)
  U2o = span{1[pi(a)=k, pi(b)=l]}                     = U2u + (n-2,1,1)
Variance shares: V(n-1,1)=|P_U1 f|^2-mu^2, V(n-2,2)=|P_U2u f|^2-|P_U1 f|^2, V(n-2,1,1)=|P_U2o f|^2-|P_U2u f|^2,
rest = |f|^2-|P_U2o f|^2.  (alpha) = Var_k E[f_i | pi(i)=k] (own position only).
Noise: f is estimated by Monte Carlo; every squared norm is estimated by the cross product of
independent replicates (unbiased); SE by jackknife over replicates (exhaustive) or over halves (sampled).
"""
import itertools, json, math, sys, time, warnings
warnings.filterwarnings('ignore', message='.*encountered in matmul')
import numpy as np
import m1order as M
import style as ST

# ---------------------------------------------------------------- mechanisms
def load(name):
    p = dict(M.DEFAULT); p.update(json.load(open(f"calib_{name}.json"))); return p

def mechanism(name):
    """returns (p, type mechanism letter or None, parameter, toy)"""
    if name == "R1":       p = load("base"); p["rule"] = "R1"; return p, None, 0.0
    if name == "R3":       return load("base"), None, 0.0
    if name == "step":     p = load("anchor"); p.update(rule="R1", eta=1.5, eta_shape="step", eta_len=3); return p, None, 0.0
    if name == "HEAPb":    p = load("base"); p.update(rule="HEAP", tie="block"); return p, None, 0.0
    if name == "A":        p = load("base"); p.update(disc="A", lam=0.25); return p, None, 0.0
    if name in ("P", "C", "F", "V"):
        par = dict(P=0.6, C=0.25, F=1.0, V=1.0)[name]; return load("base"), name, par
    if name == "R1V":      p = load("base"); p["rule"] = "R1"; return p, "V", 1.0
    if name == "stepV":    p = load("anchor"); p.update(rule="R1", eta=1.5, eta_shape="step", eta_len=3); return p, "V", 1.0
    if name == "Vpm":      return load("base"), "Vpm", 1.0     # constructed: novelty +dV at positions <= n/2, -dV after
    if name == "R1Vpm":    p = load("base"); p["rule"] = "R1"; return p, "Vpm", 1.0
    raise KeyError(name)

def simulate_acts(P, qual, types, name, seed):
    """P (N,n) act at each position. Returns Y (N,n): 1 if act a advanced (indexed by act)."""
    N, n = P.shape
    p, tm, par = mechanism(name); p = dict(p); p["n"] = n
    R = M.draw(N, n, p["J"], seed)
    R["q"] = qual[P]
    g = types[P]
    if tm is None:
        S = M.simulate(p, R)["S"]
    elif tm == "Vpm":
        X, _ = ST.perceptions(p, R, g, "V", 0.0)
        sw = np.zeros((N, n)); sw[:, 1:] = g[:, 1:] != g[:, :-1]
        sign = np.where(np.arange(n) < n / 2, 1.0, -1.0)     # positions 1..n/2 : +, later : -
        tadd = (par * sw * sign)[:, None, :] * np.ones((1, p["J"], 1))
        R2 = dict(R); R2["X"] = X; R2["tadd"] = tadd
        S = M.simulate(p, R2)["S"]
    else:
        S = ST.run(p, R, g, tm, par)
    adv, _, _ = M.outcomes(S, R)
    Y = np.zeros((N, n))
    np.put_along_axis(Y, P, adv.astype(float), axis=1)
    return Y

# ---------------------------------------------------------------- fields
def field(name, n):
    """qualities (descending, strongest first) and types."""
    z = np.array([math.sqrt(2) * erfinv(1 - 2 * (i + 0.5) / n) for i in range(n)])  # normal quantiles
    if name == "E":       return z, np.zeros(n, int)
    if name == "Q0":      return np.zeros(n), np.zeros(n, int)                     # exchangeable acts (check)
    if name == "Talt":    return z, np.arange(n) % 2                                 # A,B,A,B by quality rank
    if name == "Tpair":   # equal-quality pairs of different types (n even)
        lev = np.array([math.sqrt(2) * erfinv(1 - 2 * (j + 0.5) / (n // 2)) for j in range(n // 2)])
        return np.repeat(lev, 2), np.tile([0, 1], n // 2)
    raise KeyError(name)

def erfinv(y):
    # Newton on erf (math.erf), adequate to 1e-12
    x = 0.0
    for _ in range(100):
        e = math.erf(x) - y
        x -= e / (2 / math.sqrt(math.pi) * math.exp(-x * x))
        if abs(e) < 1e-15: break
    return x

# ---------------------------------------------------------------- exhaustive bases
def bases(n):
    P = np.array(list(itertools.permutations(range(n))), dtype=np.int64)   # P[s,k] = act at k
    pos = np.argsort(P, axis=1)                                             # pos[s,a] = position of act a
    S = len(P)
    X1 = np.zeros((S, n * n))
    for a in range(n):
        X1[np.arange(S), a * n + pos[:, a]] = 1
    cols_o = []
    for a in range(n):
        for b in range(n):
            if a != b:
                cols_o.append((a, b))
    X2o = np.zeros((S, n * n * n * n), dtype=np.float32)
    for a, b in cols_o:
        X2o[np.arange(S), ((a * n + b) * n + pos[:, a]) * n + pos[:, b]] = 1
    X2u = np.zeros((S, n * n * n * n), dtype=np.float32)
    for a in range(n):
        for b in range(a + 1, n):
            lo = np.minimum(pos[:, a], pos[:, b]); hi = np.maximum(pos[:, a], pos[:, b])
            X2u[np.arange(S), ((a * n + b) * n + lo) * n + hi] = 1
    def orth(X):
        X = X[:, np.abs(X).sum(0) > 0].astype(np.float64)
        U, s, _ = np.linalg.svd(X, full_matrices=False)
        r = int((s > s[0] * 1e-9).sum())
        return U[:, :r]
    Q = dict(U1=orth(X1), U2u=orth(X2u), U2o=orth(X2o))
    return P, pos, Q

# ---------------------------------------------------------------- component estimates
def components_exhaustive(F, pos, Q):
    """F (K, S, n): K independent replicate estimates of f_i at every permutation.
    Returns per act: dict of unbiased estimates (mean over replicate pairs) and jackknife SE."""
    K, S, n = F.shape
    pairs = [(r, t) for r in range(K) for t in range(K) if r < t]
    def stats(r, t):
        out = {}
        f1, f2 = F[r], F[t]
        m1, m2 = f1.mean(0), f2.mean(0)
        tot = (f1 * f2).mean(0) - m1 * m2
        proj = {}
        for key in ("U1", "U2u", "U2o"):
            c1 = np.einsum('sd,sn->dn', Q[key], f1); c2 = np.einsum('sd,sn->dn', Q[key], f2)
            proj[key] = (c1 * c2).sum(0) / S
        a1 = np.array([[f1[pos[:, i] == k, i].mean() for k in range(n)] for i in range(n)])
        a2 = np.array([[f2[pos[:, i] == k, i].mean() for k in range(n)] for i in range(n)])
        alpha = ((a1 - m1[:, None]) * (a2 - m2[:, None])).mean(1)
        out["total"] = tot
        out["alpha"] = alpha
        out["(n-1,1)"] = proj["U1"] - m1 * m2
        out["(n-2,2)"] = proj["U2u"] - proj["U1"]
        out["(n-2,1,1)"] = proj["U2o"] - proj["U2u"]
        out["rest"] = (f1 * f2).mean(0) - proj["U2o"]
        out["noise"] = ((f1 - f2) ** 2).mean(0) / 2          # Var of one replicate's estimate
        out["mean"] = (m1 + m2) / 2
        return out
    allst = {pr: stats(*pr) for pr in pairs}
    keys = allst[pairs[0]].keys()
    est = {k: np.mean([allst[pr][k] for pr in pairs], 0) for k in keys}
    jk = {k: [] for k in keys}
    for j in range(K):
        sub = [pr for pr in pairs if j not in pr]
        for k in keys:
            jk[k].append(np.mean([allst[pr][k] for pr in sub], 0))
    se = {k: np.sqrt((K - 1) / K * ((np.array(jk[k]) - np.mean(jk[k], 0)) ** 2).sum(0)) for k in keys}
    jkl = [{k: jk[k][j] for k in keys} for j in range(K)]
    return est, se, jkl

def run_exhaustive(n, fname, mechs, M_per, K, seed, chunk=400000):
    t0 = time.time()
    P, pos, Q = bases(n)
    print(f"# exhaustive n={n} field={fname}; dims U1={Q['U1'].shape[1]} U2u={Q['U2u'].shape[1]} U2o={Q['U2o'].shape[1]}; "
          f"draws per permutation per replicate {M_per}, replicates {K}, seed {seed}  (bases {time.time()-t0:.0f}s)")
    qual, types = field(fname, n)
    print(f"qualities {np.round(qual, 3).tolist()} types {types.tolist()}")
    S = len(P)
    res = {}
    for mi, name in enumerate(mechs):
        t1 = time.time()
        F = np.zeros((K, S, n))
        for r in range(K):
            big = np.repeat(P, M_per, axis=0)
            acc = np.zeros((S * M_per, n))
            for c0 in range(0, len(big), chunk):
                acc[c0:c0 + chunk] = simulate_acts(big[c0:c0 + chunk], qual, types, name,
                                                   seed + 1000 * mi + 100 * r + c0 // chunk)
            F[r] = acc.reshape(S, M_per, n).mean(1)
        est, se, jkl = components_exhaustive(F, pos, Q)
        res[name] = (est, se, F.mean(0))
        print_table(name, est, se, n, jkl)
        print(f"({time.time()-t1:.0f}s)", flush=True)
    return P, pos, Q, qual, types, res

COMPS = ["alpha", "(n-1,1)", "(n-2,2)", "(n-2,1,1)", "rest"]

def pooled(est, jkl):
    """Pooled sums and ratios with delete-one-group jackknife SEs; the sum over acts AND the ratio
    are recomputed in every deletion (covariances between acts and the error of the denominator
    are therefore included)."""
    G = len(jkl)
    def jse(vals):
        v = np.array(vals); return float(np.sqrt((G - 1) / G * ((v - v.mean()) ** 2).sum()))
    out = {"total": (float(est["total"].sum()), jse([d["total"].sum() for d in jkl]))}
    for k in COMPS:
        out[k] = (float(est[k].sum()), jse([d[k].sum() for d in jkl]),
                  float(est[k].sum() / est["total"].sum()),
                  jse([d[k].sum() / d["total"].sum() for d in jkl]))
    return out

def print_table(name, est, se, n, jkl):
    """Rule (operational convention, not a calibrated test): a pooled sum is 'resolved' only if the
    estimate is larger than its jackknife SE.  If the total is unresolved, nothing is reported; if
    a component is unresolved, its share is not reported."""
    pl = pooled(est, jkl)
    tot, se_tot = pl["total"]
    if not tot > se_tot:
        print(f"\n## mechanism {name}: total variance summed over acts {tot:.4e} (SE {se_tot:.1e}): "
              f"NOT MEASURABLE (estimate not larger than its SE); no shares reported")
        return
    print(f"\n## mechanism {name}: pooled over acts (sum of components / sum of total variance); jackknife over {len(jkl)} groups, ratio recomputed per deletion")
    print(f"total variance summed over acts {tot:.4e} (SE {se_tot:.1e}); "
          f"Monte Carlo noise variance of one replicate's f, summed {est['noise'].sum():.2e}")
    print("| component | pooled sum | SE of sum | resolved | share of variance | SE of share |")
    print("|---|---|---|---|---|---|")
    for k in COMPS:
        lab = "(alpha) own position only [part of (n-1,1)]" if k == "alpha" else k
        sm, ssm, r, sr = pl[k]
        ok = sm > ssm
        print(f"| {lab} | {sm:+.4e} | {ssm:.1e} | {'yes' if ok else 'NO'} | {(f'{r:+.4f}' if ok else '—')} | {(f'{sr:.4f}' if ok else '—')} |")
    print("per act (best quality first): total variance; shares alpha / (n-1,1) / (n-2,2) / (n-2,1,1) / rest (descriptive, no SEs)")
    for i in range(n):
        t = est["total"][i]
        sh = " / ".join(f"{est[k][i]/t:+.3f}" if t > 1e-6 else "—" for k in COMPS)
        print(f"  act {i}: mean f {est['mean'][i]:.4f}, var {t:.2e} (SE {se['total'][i]:.1e}); {sh}")

if __name__ == "__main__":
    n = int(sys.argv[1]); fname = sys.argv[2]; mechs = sys.argv[3].split(",")
    M_per = int(sys.argv[4]); K = int(sys.argv[5]); seed = int(sys.argv[6])
    run_exhaustive(n, fname, mechs, M_per, K, seed)
