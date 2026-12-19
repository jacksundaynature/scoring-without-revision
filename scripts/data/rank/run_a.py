"""Part A: permutation models for the judges' first-round rankings.  Descriptive / exploratory.

Usage: python3 -I rank/run_a.py data rank/out
Voters: the judges only (in 2001 the 7 judges; the audience venues are not judges and use another scale).
Each judge's scores give a weak order; ties are an unobserved order among the tied acts (models.py).

Fits: Mallows by maximum likelihood (centre = exact Kemeny median; theta finite in every contest).  Plackett-Luce and
Thurstone: in six contests no finite maximum-likelihood estimate exists (a separating set of acts, see
models.separating_sets), so both are fitted by penalised likelihood (MAP) with an independent N(0, 2^2) prior on
each log-worth / mean; the unpenalised optimum is reported only where no separating set exists.

References (fixed procedure, SETTINGS below): every simulated judge draws a full ranking from the model and the
judge's observed tie pattern (block sizes by position) is imposed.  "plug": the fitted values; "cal": the dispersion
multiplied by c*, chosen by bisection (common random numbers, SETTINGS["ncal"] profiles, SETTINGS["cal_iter"] steps
on log c in [0.02, 5]) so that the simulated mean Kendall tau_b between judges equals the observed one.
Statistics: cycles among all triples (strict + with draws), variance across judges of each judge's mean tau_b with
the others (heterogeneity), Borda-order discordance within the top half minus within the bottom half (topbot),
mean tau_b, and the pairwise-share deviation (in-sample; not interpreted).
Pooled over contests: sum of standardised statistics; reference = sum of standardised replicates (assumes the
per-contest references are calibrated; the full-procedure null distribution of the pooled sum is produced by
check_size_a.py and combined in summarize.py).
Outputs (aggregates by year only, no names): rank/out/a_year.csv, a_tests.csv, a_pooled.csv.
"""
import collections
import csv
import itertools
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import models as M  # noqa: E402
import numpy as np  # noqa: E402

SEED = 20261221
SETTINGS = dict(B=1000, ncal=300, cal_iter=16)  # used unchanged by check_size_a.py
MODELS = ("mallows", "pl", "thurstone")
STATS = [("cycles", "upper"), ("tau_het", "upper"), ("topbot", "two"), ("tau_mean", "two"), ("pairs_sq", "upper")]


def load(d):
    S = collections.defaultdict(lambda: collections.defaultdict(dict))
    with open(os.path.join(d, "m1_scores.csv"), encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if r["judge"].startswith("一般:"):
                continue
            S[int(r["year"])][r["judge"]][r["act"]] = int(r["score"])
    return S


def contest_profiles(S, y):
    judges = list(S[y])
    acts = list(S[y][judges[0]])
    tot = {a: sum(S[y][j][a] for j in judges) for a in acts}
    acts.sort(key=lambda a: -tot[a])  # index 0 = largest judges' total (labels only)
    return [[S[y][j][a] for a in acts] for j in judges], [tot[a] for a in acts]


def tie_patterns(prof):
    pats = []
    for sc in prof:
        pat = []
        for k, Bk in enumerate(M.blocks_of(sc)):
            pat += [-k] * len(Bk)
        pats.append(np.array(pat, dtype=float))
    return np.array(pats)


_TRI = {}


def stats_batch(P):
    """P: b x J x n scores (higher = better).  Returns dict of arrays of length b (share: b x pairs)."""
    b, J, n = P.shape
    if n not in _TRI:
        T = np.array(list(itertools.combinations(range(n), 3)))
        _TRI[n] = (T, list(itertools.permutations(range(3))), np.triu_indices(n, 1), np.triu_indices(J, 1))
    T, perms, iu, _ = _TRI[n]
    ju = np.triu_indices(J, 1)
    Sg = np.sign(P[:, :, :, None] - P[:, :, None, :])  # b J n n
    Mg = Sg.sum(axis=1)  # b n n
    share = (Sg > 0).sum(axis=1)[:, iu[0], iu[1]] / J
    a, bb, c = T[:, 0], T[:, 1], T[:, 2]
    m_ab, m_bc, m_ca = Mg[:, a, bb], Mg[:, bb, c], Mg[:, c, a]
    strict = ((m_ab > 0) & (m_bc > 0) & (m_ca > 0)) | ((m_ab < 0) & (m_bc < 0) & (m_ca < 0))
    R = Mg >= 0
    draw = np.zeros_like(strict)
    for x, yy, z in perms:
        X, Y, Z = T[:, x], T[:, yy], T[:, z]
        draw |= R[:, X, Y] & R[:, Y, Z] & ~R[:, X, Z]
    draw &= ~strict
    flat = Sg.reshape(b, J, n * n)
    num = np.einsum("bjk,blk->bjl", flat, flat)
    nz = np.abs(flat).sum(axis=2)
    tau = num / np.sqrt(nz[:, :, None] * nz[:, None, :])
    taus = tau[:, ju[0], ju[1]]
    per = (tau.sum(axis=2) - 1.0) / (J - 1)
    borda = ((Sg > 0).sum(axis=3) + 0.5 * (Sg == 0).sum(axis=3) - 0.5).sum(axis=1)  # b n
    order = np.lexsort((np.broadcast_to(np.arange(n), (b, n)), -borda), axis=1)
    h = n // 2

    def disc(idx):
        tot = np.zeros(b)
        cnt = 0
        for i in range(len(idx)):
            for k in range(i + 1, len(idx)):
                x, z = order[:, idx[i]], order[:, idx[k]]
                tot += (Sg[np.arange(b)[:, None], np.arange(J)[None, :], x[:, None], z[:, None]] < 0).sum(axis=1)
                cnt += J
        return tot / cnt
    topbot = disc(list(range(h))) - disc(list(range(n - h, n)))
    return dict(share=share, cycles=(strict.sum(axis=1) + draw.sum(axis=1)).astype(float), strict=strict.sum(axis=1),
                tau_mean=taus.mean(axis=1), tau_sd=taus.std(axis=1), tau_het=per.var(axis=1), topbot=topbot)


def impose_batch(rank_rows, patterns):
    """rank_rows: b x J x n (acts best -> worst); patterns: J x n block score by position.  Returns b x J x n."""
    b, J, n = rank_rows.shape
    P = np.empty((b, J, n))
    bi = np.arange(b)[:, None, None]
    ji = np.arange(J)[None, :, None]
    P[bi, ji, rank_rows] = np.broadcast_to(patterns[None, :, :], (b, J, n))
    return P


def fit_one(name, prof, n, pl=None):
    if name == "mallows":
        return M.fit_mallows(prof, n)
    if name == "pl":
        return M.fit_pl_map(prof, n)
    pl = pl or M.fit_pl_map(prof, n)
    P = np.array(prof, float)
    sd = P.std(axis=1, keepdims=True)
    z0 = (P - P.mean(axis=1, keepdims=True)) / np.where(sd > 0, sd, 1)
    return M.fit_thurstone_map(prof, n, [z0.mean(axis=0), pl["lw"] * 0.6])  # two starts, the better optimum kept


def fit_all(prof, n, models=MODELS):
    out = {}
    if "pl" in models or "thurstone" in models:
        out["pl"] = fit_one("pl", prof, n)
    if "mallows" in models:
        out["mallows"] = fit_one("mallows", prof, n)
    if "thurstone" in models:
        out["thurstone"] = fit_one("thurstone", prof, n, out["pl"])
    return out


def draw_inputs(name, size, n, rng):
    if name == "mallows":
        return rng.random((size, n))
    if name == "pl":
        return rng.gumbel(size=(size, n))
    return rng.standard_normal((size, n))


def sample(name, fit, c, Rin):
    if name == "mallows":
        return M.sample_mallows_u(fit["order"], c * fit["theta"], Rin)
    if name == "pl":
        return M.sample_pl_g(c * fit["lw"], Rin)
    return M.sample_thurstone_e(c * fit["mu"], Rin)


def calibrate(name, fit, patterns, target, rng, settings):
    J, n = patterns.shape
    nb = settings["ncal"]
    Rin = draw_inputs(name, nb * J, n, rng)
    lo, hi = math.log(0.02), math.log(5.0)
    for _ in range(settings["cal_iter"]):
        mid = (lo + hi) / 2
        st = stats_batch(impose_batch(sample(name, fit, math.exp(mid), Rin).reshape(nb, J, n), patterns))
        if st["tau_mean"].mean() < target:
            lo = mid
        else:
            hi = mid
    return math.exp((lo + hi) / 2)


def pvalue(ov, sv, side):
    B = len(sv)
    if side == "upper":
        return (1 + (sv >= ov - 1e-12).sum()) / (B + 1)
    lo = (1 + (sv <= ov + 1e-12).sum()) / (B + 1)
    hi = (1 + (sv >= ov - 1e-12).sum()) / (B + 1)
    return min(1.0, 2 * min(lo, hi))


def procedure(prof, rng, settings, variants=("cal",), fits=None, models=MODELS):
    """The fixed procedure for one contest.  Returns fits, observed stats and, per (model, variant), c and per
    statistic (observed, mean, sd, p, z, standardised replicate vector)."""
    n = len(prof[0])
    patterns = tie_patterns(prof)
    J = len(prof)
    P = np.array(prof, float)[None]
    obs = {k: v[0] for k, v in stats_batch(P).items()}
    fits = fits or fit_all(prof, n, models)
    res = {}
    B = settings["B"]
    for name in models:
        for var in variants:
            c = 1.0 if var == "plug" else calibrate(name, fits[name], patterns, obs["tau_mean"], rng, settings)
            sims = stats_batch(impose_batch(sample(name, fits[name], c, draw_inputs(name, B * J, n, rng)).reshape(B, J, n), patterns))
            mshare = sims["share"].mean(axis=0)
            sims["pairs_sq"] = ((sims["share"] - mshare) ** 2).sum(axis=1)
            ob = dict(obs)
            ob["pairs_sq"] = float(((obs["share"] - mshare) ** 2).sum())
            out = dict(c=c)
            for st, side in STATS:
                sv = sims[st]
                sd = sv.std()
                out[st] = dict(obs=float(ob[st]), mean=float(sv.mean()), sd=float(sd), p=pvalue(ob[st], sv, side),
                               z=float((ob[st] - sv.mean()) / sd) if sd > 0 else 0.0,
                               zs=(sv - sv.mean()) / sd if sd > 0 else np.zeros(B))
            res[(name, var)] = out
    return fits, obs, res


def pooled_p(zo, zs, side):
    return pvalue(zo, zs, side)


def main():
    d, o = sys.argv[1], sys.argv[2]
    S = load(d)
    rng = np.random.default_rng(SEED)
    B = SETTINGS["B"]
    yrows, trows = [], []
    zsum = collections.defaultdict(lambda: np.zeros(B))
    zobs = collections.defaultdict(float)
    for y in sorted(S):
        prof, tot = contest_profiles(S, y)
        n, J = len(prof[0]), len(prof)
        sep = M.separating_sets(prof, n)
        fits, obs, res = procedure(prof, rng, SETTINGS, variants=("plug", "cal"))
        ml, pl, th = fits["mallows"], fits["pl"], fits["thurstone"]
        # unpenalised optimum only where no separating set exists
        if not sep:
            pl_mle = M.fit_pl(prof, n)
            th_mle = M.fit_thurstone(prof, n, th["mu"])
        tops_k = {tuple(sorted(order[:3])) for order in ml["orders"]}
        tot_top = (0, 1, 2)
        Pobs = np.array(prof, float)
        Sg = np.sign(Pobs[:, :, None] - Pobs[:, None, :])
        bt = ((Sg > 0).sum(axis=2) + 0.5 * (Sg == 0).sum(axis=2)).sum(axis=0)
        bo = sorted(range(n), key=lambda i: -bt[i])
        row = dict(year=y, acts=n, judges=J, separating_sets=";".join("{" + ",".join(f"#{i + 1}" for i in T) + "}" for T in sep),
                   kemeny_optima=ml["n_opt"], kemeny_top3_all_equal_total=int(tops_k == {tot_top}),
                   kemeny_top3_some_equal_total=int(tot_top in tops_k), kemeny_top3_sets=len(tops_k),
                   borda_top3_equals_total=int(tuple(sorted(bo[:3])) == tot_top), total_tie_at_cut=int(tot[2] == tot[3]),
                   borda_tie_at_cut=int(bt[bo[2]] == bt[bo[3]]), kemeny_cost=ml["kemeny_cost"],
                   mallows_theta=f"{ml['theta']:.6f}", ll_mallows=f"{ml['loglik']:.4f}",
                   pl_map_logworth_sd=f"{pl['lw'].std():.4f}", thurstone_map_mu_sd=f"{th['mu'].std():.4f}",
                   ll_pl_at_map=f"{pl['loglik']:.4f}", ll_thurstone_at_map=f"{th['loglik']:.4f}",
                   pl_mle_logworth_sd=f"{pl_mle['lw'].std():.4f}" if not sep else "no finite MLE",
                   thurstone_mle_mu_sd=f"{th_mle['mu'].std():.4f}" if not sep else "no finite MLE",
                   ll_pl_mle=f"{pl_mle['loglik']:.4f}" if not sep else "supremum not attained",
                   ll_thurstone_mle=f"{th_mle['loglik']:.4f}" if not sep else "supremum not attained",
                   obs_cycles=int(obs["cycles"]), obs_strict=int(obs["strict"]), obs_tau_mean=f"{obs['tau_mean']:.4f}",
                   obs_tau_sd=f"{obs['tau_sd']:.4f}", obs_tau_het=f"{obs['tau_het']:.5f}", obs_topbot=f"{obs['topbot']:.4f}")
        for (name, var), out in res.items():
            tag = name if var == "plug" else name + "_cal"
            row[f"{tag}_scale"] = f"{out['c']:.4f}"
            row[f"{tag}_pred_cycles"] = f"{out['cycles']['mean']:.3f}"
            row[f"{tag}_pred_tau_mean"] = f"{out['tau_mean']['mean']:.4f}"
            row[f"{tag}_pred_topbot"] = f"{out['topbot']['mean']:.4f}"
            for st, side in STATS:
                row[f"{tag}_p_{st}"] = f"{out[st]['p']:.4f}"
                zsum[(tag, st)] += out[st]["zs"]
                zobs[(tag, st)] += out[st]["z"]
                trows.append(dict(year=y, model=tag, statistic=st, observed=f"{out[st]['obs']:.5f}", sim_mean=f"{out[st]['mean']:.5f}",
                                  sim_sd=f"{out[st]['sd']:.5f}", z=f"{out[st]['z']:.3f}", p=f"{out[st]['p']:.4f}", side=side))
        yrows.append(row)
        print(y, "done", file=sys.stderr, flush=True)
    prow = []
    for (tag, st), zo in zobs.items():
        side = dict(STATS)[st]
        ps = [float(t["p"]) for t in trows if t["model"] == tag and t["statistic"] == st]
        prow.append(dict(model=tag, statistic=st, side=side, z_sum=f"{zo:.4f}", p_replicate_sum=f"{pooled_p(zo, zsum[(tag, st)], side):.4f}",
                         contests_p_lt_05=sum(p < 0.05 for p in ps), min_p=f"{min(ps):.4f}"))
    for name, rows in (("a_year.csv", yrows), ("a_tests.csv", trows), ("a_pooled.csv", prow)):
        with open(os.path.join(o, name), "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)
    print("written", file=sys.stderr)


if __name__ == "__main__":
    main()
