"""Context effects of the preceding act in the published first-round scores: descriptive, with a permutation
null, a model null (calibrated sequential-scoring model without context effects) and a contrast alternative.
The procedure is fixed in notes.md before the run.

Usage: python3 -I context/context.py data context/out [anchor]
Statistics (see notes.md):
  beta_J  pooled slope of the double-centred residual r_jk = z_jk - abar_k on the same judge's r_j,k-1;
  beta_C  slope of the act mean abar_k on abar_k-1 over pairs of acts whose positions were drawn by lot.
Outputs: out/ctx_year.csv, out/ctx_pooled.csv, out/ctx_gamma.csv, out/ctx_dispersion.csv, out/ctx_alternatives.csv,
out/ctx_summary.md  (suffix _anchor for the
anchor calibration).  Per-contest aggregates only; no names.
"""
import collections
import csv
import json
import math
import os
import site
import sys

sys.path.append(site.getusersitepackages())
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402
import m1order as MO  # noqa: E402

SETTINGS = dict(n_perm=10000, n_null=2000, n_gamma=500, gammas=[round(-0.5 + 0.05 * i, 2) for i in range(21)],
                seed_perm=20261240, seed_null=20261231, seed_gamma=20261232)


def load(d):
    S = collections.defaultdict(lambda: collections.defaultdict(dict))
    with open(os.path.join(d, "m1_scores.csv"), encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if r["judge"].startswith("一般:"):
                continue
            S[int(r["year"])][r["judge"]][int(r["order"])] = int(r["score"])
    out = {}
    for y in sorted(S):
        judges = list(S[y])
        orders = sorted(S[y][judges[0]])
        assert orders == list(range(1, len(orders) + 1))
        out[y] = np.array([[S[y][j][k] for k in orders] for j in judges], float)  # J x n, columns = positions
    return out


def fixed_last(y):
    """2002-2016: the repechage act is placed last (not drawn by lot)."""
    return 2002 <= y <= 2016


def parts(X, drop_last):
    """X: (..., J, n) scores.  Returns numerators and denominators of beta_J and beta_C (arrays over leading dims)."""
    m = X.mean(-1, keepdims=True)
    sd = X.std(-1, keepdims=True)
    sd = np.where(sd > 0, sd, 1.0)
    Z = (X - m) / sd
    a = Z.mean(-2)                                  # (..., n) act means
    R = Z - a[..., None, :]
    nJ = (R[..., 1:] * R[..., :-1]).sum((-1, -2))
    dJ = (R[..., :-1] ** 2).sum((-1, -2))
    hi = a.shape[-1] - 1 if drop_last else a.shape[-1]   # pairs (k-1, k) with k <= hi (1-based: exclude k = n)
    nC = (a[..., 1:hi] * a[..., :hi - 1]).sum(-1)
    dC = (a[..., :hi - 1] ** 2).sum(-1)
    return nJ, dJ, nC, dC


def perm_parts(X, drop_last, rng, B):
    """Randomisation reference (revision 2): the acts whose positions were drawn by lot are permuted jointly, i.e.
    whole columns move together and every statistic is recomputed.  Exact under the sharp null that the score
    matrix, as a function of the acts, does not depend on the running order at all; it does not isolate context
    effects from other order dependence (for example sequential scoring itself)."""
    J, n = X.shape
    hi = n - 1 if drop_last else n
    idx = np.argsort(rng.random((B, hi)), axis=-1)
    idx = np.concatenate([idx, np.broadcast_to(np.arange(hi, n), (B, n - hi))], -1)
    Xp = X[:, idx].transpose(1, 0, 2)          # B x J x n
    return parts(Xp, drop_last)


def simulate(p0, n, J, N, gamma, seed, kind="own"):
    """kind "own": x'_jk = x_jk + gamma (x_jk - x_j,k-1) for every judge (contrast C with one type);
    "mixed": the same with gamma for the first ceil(J/2) judges and -gamma for the others;
    "common": x'_jk = x_jk + gamma (q_k - q_k-1), the same shift for all judges (acts' common values only)."""
    p = dict(p0, n=n, J=J)
    R = MO.draw(N, n, J, seed)
    common = R["q"] + p["tau"] * R["c"] + p["delta"] * R["d"][:, None]
    X = common[:, None, :] + p["sigma"] * R["e"]
    if gamma != 0:
        Xc = X.copy()
        if kind == "common":
            Xc[:, :, 1:] = X[:, :, 1:] + gamma * (common[:, None, 1:] - common[:, None, :-1])
        else:
            gv = np.full(J, gamma)
            if kind == "mixed":
                gv[(J + 1) // 2:] = -gamma
            Xc[:, :, 1:] = X[:, :, 1:] + gv[None, :, None] * (X[:, :, 1:] - X[:, :, :-1])
        R["X"] = Xc
    return MO.simulate(p, R)["S"]


def pval_two(obs, ref):
    B = len(ref)
    lo = (1 + (ref <= obs + 1e-12).sum()) / (B + 1)
    hi = (1 + (ref >= obs - 1e-12).sum()) / (B + 1)
    return min(1.0, 2 * min(lo, hi))


def mcse(p, B):
    """Approximate Monte Carlo SE of a doubled-tail p-value."""
    t = min(p / 2, 0.5)
    return 2 * math.sqrt(t * (1 - t) / B)


def wilson(k, n, z=1.959964):
    ph = k / n
    c = (ph + z * z / (2 * n)) / (1 + z * z / n)
    h = z * math.sqrt(ph * (1 - ph) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return c - h, c + h


def holm(ps):
    k = len(ps)
    order = sorted(range(k), key=lambda i: ps[i])
    adj, run = [0.0] * k, 0.0
    for r, i in enumerate(order):
        run = max(run, min(1.0, (k - r) * ps[i]))
        adj[i] = run
    return adj


def main():
    d, o = sys.argv[1], sys.argv[2]
    tag = sys.argv[3] if len(sys.argv) > 3 else "base"
    sfx = "" if tag == "base" else "_" + tag
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, f"calib_{tag}.json")) as fh:
        p0 = json.load(fh)
    data = load(d)
    years = sorted(data)
    st = SETTINGS
    # observed
    obs = {y: parts(data[y], fixed_last(y)) for y in years}
    tot = np.array([sum(obs[y][i] for y in years) for i in range(4)])
    bJ_obs, bC_obs = tot[0] / tot[1], tot[2] / tot[3]
    # permutation null (pooled with independent permutations per contest)
    rng = np.random.default_rng(st["seed_perm"])
    permP = {y: perm_parts(data[y], fixed_last(y), rng, st["n_perm"]) for y in years}
    ptot = [sum(permP[y][i] for y in years) for i in range(4)]
    bJ_perm, bC_perm = ptot[0] / ptot[1], ptot[2] / ptot[3]
    # model null and gamma grid
    sims = {}
    for gi, g in enumerate(st["gammas"]):
        N = st["n_null"] if g == 0 else st["n_gamma"]
        acc = None
        per = {}
        for yi, y in enumerate(years):
            J, n = data[y].shape
            seed = (st["seed_null"] if g == 0 else st["seed_gamma"]) * 100 + yi * 7 + gi * 1000003
            Ssim = simulate(p0, n, J, N, g, seed)
            pr = parts(Ssim, fixed_last(y))
            per[y] = pr
            acc = list(pr) if acc is None else [a + b for a, b in zip(acc, pr)]
        sims[g] = dict(bJ=acc[0] / acc[1], bC=acc[2] / acc[3], per=per)
        print("gamma", g, file=sys.stderr, flush=True)
    null = sims[0.0]
    # revision 2: gamma grid for the purely common mechanism as well (gamma = 0 shared with the null)
    sims_common = {0.0: null}
    for gi, g in enumerate(st["gammas"]):
        if g == 0:
            continue
        acc = None
        for yi, y in enumerate(years):
            J, n = data[y].shape
            pr = parts(simulate(p0, n, J, st["n_gamma"], g, st["seed_gamma"] * 100 + 50 + yi * 7 + gi * 1000003, "common"), fixed_last(y))
            acc = list(pr) if acc is None else [a + b for a, b in zip(acc, pr)]
        sims_common[g] = dict(bJ=acc[0] / acc[1], bC=acc[2] / acc[3])
        print("common gamma", g, file=sys.stderr, flush=True)
    # per-year rows
    rows = []
    for y in years:
        nJ, dJ, nC, dC = obs[y]
        bj, bc = nJ / dJ, nC / dC
        pj = null["per"][y]
        mj = pj[0] / pj[1]
        mc = pj[2] / pj[3]
        pp = permP[y]
        rows.append(dict(year=y, acts=data[y].shape[1], judges=data[y].shape[0], pairs_C=data[y].shape[1] - (2 if fixed_last(y) else 1),
                         beta_J=f"{bj:.4f}", beta_J_model_mean=f"{mj.mean():.4f}", p_J_model=f"{pval_two(bj, mj):.4f}",
                         beta_J_perm_mean=f"{(pp[0] / pp[1]).mean():.4f}", p_J_perm=f"{pval_two(bj, pp[0] / pp[1]):.4f}",
                         beta_C=f"{bc:.4f}", beta_C_model_mean=f"{mc.mean():.4f}", p_C_model=f"{pval_two(bc, mc):.4f}",
                         beta_C_perm_mean=f"{(pp[2] / pp[3]).mean():.4f}", p_C_perm=f"{pval_two(bc, pp[2] / pp[3]):.4f}"))
    for key in ("p_J_model", "p_C_model", "p_J_perm", "p_C_perm"):
        adj = holm([float(r[key]) for r in rows])
        for r, a in zip(rows, adj):
            r[key + "_holm21"] = f"{a:.4f}"
    tab = ["| year | acts × judges | $\\beta_J$ | (M) mean | $p$ | $\\beta_C$ | (M) mean | $p$ |", "|---|---|---|---|---|---|---|---|"]
    for y in years:
        nJ, dJ, nC, dC = obs[y]
        pj = null["per"][y]
        mj, mc = pj[0] / pj[1], pj[2] / pj[3]
        tab.append(f"| {y} | {data[y].shape[1]} × {data[y].shape[0]} | {nJ / dJ:.3f} | {mj.mean():.3f} | {pval_two(nJ / dJ, mj):.3f} | "
                   f"{nC / dC:.3f} | {mc.mean():.3f} | {pval_two(nC / dC, mc):.3f} |")
    with open(os.path.join(o, f"ctx_table{sfx}.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(tab) + "\n")
    with open(os.path.join(o, f"ctx_year{sfx}.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    # pooled
    pJm, pCm = pval_two(bJ_obs, null["bJ"]), pval_two(bC_obs, null["bC"])
    hm = holm([pJm, pCm])
    pooled = [dict(statistic="beta_J", observed=f"{bJ_obs:.4f}", model_null_mean=f"{null['bJ'].mean():.4f}", model_null_sd=f"{null['bJ'].std():.4f}",
                   diff_from_model=f"{bJ_obs - null['bJ'].mean():.4f}", p_model=f"{pJm:.4f}", p_model_holm2=f"{hm[0]:.4f}",
                   p_model_mcse=f"{mcse(pJm, len(null['bJ'])):.4f}",
                   perm_mean=f"{bJ_perm.mean():.4f}", perm_sd=f"{bJ_perm.std():.4f}", p_perm=f"{pval_two(bJ_obs, bJ_perm):.4f}"),
              dict(statistic="beta_C", observed=f"{bC_obs:.4f}", model_null_mean=f"{null['bC'].mean():.4f}", model_null_sd=f"{null['bC'].std():.4f}",
                   diff_from_model=f"{bC_obs - null['bC'].mean():.4f}", p_model=f"{pCm:.4f}", p_model_holm2=f"{hm[1]:.4f}",
                   p_model_mcse=f"{mcse(pCm, len(null['bC'])):.4f}",
                   perm_mean=f"{bC_perm.mean():.4f}", perm_sd=f"{bC_perm.std():.4f}", p_perm=f"{pval_two(bC_obs, bC_perm):.4f}")]
    with open(os.path.join(o, f"ctx_pooled{sfx}.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(pooled[0]))
        w.writeheader()
        w.writerows(pooled)
    # gamma grid: mean, quantiles, power against the gamma = 0 two-sided 5% region, acceptance of the observed value
    qJ = np.quantile(null["bJ"], [0.025, 0.975])
    qC = np.quantile(null["bC"], [0.025, 0.975])
    for mech, SS, fname in (("own", sims, f"ctx_gamma{sfx}.csv"), ("common", sims_common, f"ctx_gamma_common{sfx}.csv")):
      grows = []
      for g in st["gammas"]:
        s = SS[g]
        row = dict(gamma=g, pools=len(s["bJ"]))
        for k, ob, q0 in (("J", bJ_obs, qJ), ("C", bC_obs, qC)):
            v = s["b" + k]
            lo, hi = np.quantile(v, [0.025, 0.975])
            row.update({f"beta_{k}_mean": f"{v.mean():.4f}", f"beta_{k}_q025": f"{lo:.4f}", f"beta_{k}_q975": f"{hi:.4f}",
                        f"power_{k}": f"{((v < q0[0]) | (v > q0[1])).mean():.4f}", f"obs_inside_{k}": int(lo <= ob <= hi)})
        grows.append(row)
      with open(os.path.join(o, fname), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(grows[0]))
        w.writeheader()
        w.writerows(grows)
      if mech == "own":
        grows_own = grows
      else:
        grows_common = grows
    # added after the first run (post hoc, notes.md): dispersion of the per-contest slopes and other alternatives
    def zstats(per_sim, per_obs=None):
        """Per pool: number of contests with two-sided p < .05 and sum of squared standardised slopes, for J and C."""
        out = {}
        for k, (a, b) in (("J", (0, 1)), ("C", (2, 3))):
            cnt, D = 0, 0
            for y in years:
                ref = null["per"][y][a] / null["per"][y][b]
                mu, sd = ref.mean(), ref.std()
                lo, hi = np.quantile(ref, [0.025, 0.975])
                v = per_obs[y][a] / per_obs[y][b] if per_obs is not None else per_sim[y][a] / per_sim[y][b]
                cnt = cnt + ((v < lo) | (v > hi))
                D = D + ((v - mu) / sd) ** 2
            out[k] = (cnt, D)
        return out
    zo = zstats(None, obs)
    zn = zstats(null["per"])
    extra = []
    for k in ("J", "C"):
        c_obs, D_obs = zo[k]
        c_n, D_n = zn[k]
        extra.append(dict(statistic=f"beta_{k}", contests_outside_central95=int(c_obs), null_mean_count=f"{c_n.mean():.3f}",
                          p_count=f"{(1 + (c_n >= c_obs).sum()) / (len(c_n) + 1):.4f}", dispersion_sum_z2=f"{D_obs:.3f}",
                          null_mean_dispersion=f"{D_n.mean():.3f}", p_dispersion=f"{(1 + (D_n >= D_obs - 1e-12).sum()) / (len(D_n) + 1):.4f}"))
    # the same dispersion against the randomisation reference (revision 2): per-year mean/SD from the joint column
    # permutations, null distribution from the same permutation draws (independent across years)
    for k, (a_, b_) in (("J", (0, 1)), ("C", (2, 3))):
        D_obs, Dn, c_obs, cn = 0.0, 0.0, 0, 0
        for y in years:
            ref = permP[y][a_] / permP[y][b_]
            mu, sd = ref.mean(), ref.std()
            lo, hi = np.quantile(ref, [0.025, 0.975])
            v = obs[y][a_] / obs[y][b_]
            D_obs += ((v - mu) / sd) ** 2
            c_obs += int(v < lo or v > hi)
            Dn = Dn + ((ref - mu) / sd) ** 2
            cn = cn + ((ref < lo) | (ref > hi))
        extra.append(dict(statistic=f"beta_{k}_vs_permutation", contests_outside_central95=c_obs, null_mean_count=f"{cn.mean():.3f}",
                          p_count=f"{(1 + (cn >= c_obs).sum()) / (len(cn) + 1):.4f}", dispersion_sum_z2=f"{D_obs:.3f}",
                          null_mean_dispersion=f"{Dn.mean():.3f}", p_dispersion=f"{(1 + (Dn >= D_obs - 1e-12).sum()) / (len(Dn) + 1):.4f}"))
    with open(os.path.join(o, f"ctx_dispersion{sfx}.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(extra[0]))
        w.writeheader()
        w.writerows(extra)
    arows = []
    for kind in ("own", "mixed", "common"):
        for g in (0.25, 0.5):
            acc = None
            per = {}
            for yi, y in enumerate(years):
                J, n = data[y].shape
                pr = parts(simulate(p0, n, J, st["n_gamma"], g, st["seed_gamma"] * 10 + yi * 7 + int(g * 100) + {"own": 1, "mixed": 2, "common": 3}[kind] * 100000, kind), fixed_last(y))
                per[y] = pr
                acc = list(pr) if acc is None else [a + b for a, b in zip(acc, pr)]
            zs = zstats(per)
            for k, (a, b), q0 in (("J", (0, 1), qJ), ("C", (2, 3), qC)):
                v = acc[a] / acc[b]
                kk = int(((v < q0[0]) | (v > q0[1])).sum())
                lo_, hi_ = wilson(kk, len(v))
                arows.append(dict(kind=kind, gamma=g, statistic=f"beta_{k}", mean=f"{v.mean():.4f}",
                                  power_pooled=f"{kk / len(v):.4f}", rejections=f"{kk}/{len(v)}",
                                  wilson95=f"{lo_:.4f}-{hi_:.4f}",
                                  per_contest_rate=f"{zs[k][0].mean() / len(years):.4f}"))
            print("alt", kind, g, file=sys.stderr, flush=True)
    with open(os.path.join(o, f"ctx_alternatives{sfx}.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(arows[0]))
        w.writeheader()
        w.writerows(arows)
    # summary
    L = [f"# 文脈効果(context.py、較正 {tag})\n", f"設定: {json.dumps(st)}\n"]
    for r in pooled:
        L.append(f"- {r}")
    for mech, G in (("own", grows_own), ("common", grows_common)):
        for k in ("J", "C"):
            acc = [r["gamma"] for r in G if r[f"obs_inside_{k}"]]
            L.append(f"[{mech}] beta_{k}: 観測値が模擬の 95% 中央区間に入る γ の格子点: {acc}")
    for k in ("J", "C"):
        for key in (f"p_{k}_model", f"p_{k}_perm"):
            ps = [float(r[key]) for r in rows]
            L.append(f"{key}: p<.05 の大会 {sum(p < 0.05 for p in ps)}/21、最小 {min(ps):.4f}、Holm 後の最小 {min(float(r[key + '_holm21']) for r in rows):.4f}")
    L += [f"- {r}" for r in extra] + [f"- {r}" for r in arows]
    with open(os.path.join(o, f"ctx_summary{sfx}.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
