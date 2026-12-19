"""Build frozen_prereg.json: the predictive distributions of (M) the model (base and anchor sets), (E) the
2017-2025 contests and (U) uniform final votes, with the scoring rules' constants.

usage: python3 freeze.py OUT.json sim_base_*.npz -- sim_anchor_*.npz
Continuous quantities: quantiles at levels 0.005, 0.010, ..., 0.995; the central 50% and 90% intervals are
the 0.25/0.75 and 0.05/0.95 quantiles.  (E) for a continuous quantity is the Student-t predictive
distribution of one new value from the nine 2017-2025 values (location = their mean, scale = their SD times
sqrt(1 + 1/9), 8 degrees of freedom), clipped to the possible range of the quantity (BOUNDS).  The grid quantile score (an approximation to the CRPS) of every continuous forecast (M or E) is computed
from its stored quantile grid in the same way (score_prereg.py), so the two are scored on equal terms.
Discrete quantities: probabilities on a support fixed here (the last category is "this value or more");
probabilities are (count + 0.5) / (total + 0.5 * #categories), the same rule for model and data.
The 90% set of an ordinal discrete quantity is [q05, q95] of its distribution; for the Condorcet category
(nominal) the smallest set of most probable categories with probability >= 0.9.
"""
import hashlib
import json
import sys

import numpy as np
from scipy import stats

import qty


def env():
    import platform, scipy
    return dict(python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__)

LEVELS = [round(0.005 * i, 3) for i in range(1, 200)]
CONT = ["mean_score", "sd_score", "mean_judge_range", "sd_totals", "gap12_per_judge", "gap34_per_judge",
        "mean_finalist_position", "W_finalists", "W_all", "radius"]
SUPPORT = {   # discrete quantities: categories lo..hi; the last means "hi or more", the first "lo or fewer"
              # (only sets_delta1 uses the latter: its category 1 is "0-1"; winner_place 3 is "3 or worse")
    "tied_total_pairs": (0, 6), "early_finalists": (0, 3), "strict_cycles": (0, 2), "draw_cycles": (0, 6),
    "condorcet": (0, 2), "reversed_pairs": (0, 5), "sets_delta1": (1, 10), "loo_changes": (0, 6),
    # final vote (no model; E and U only)
    "winner_is_first": (0, 1), "winner_place": (1, 3), "unanimous": (0, 1), "vote_margin": (0, 9)}
NOMINAL = {"condorcet"}
# clipping bounds for the (E) t quantiles: possible ranges for J = 9, n = 10, scores 80..99, except the radius,
# clipped at J - 1 = 8 (the largest finite radius); the code 99 for "no tie" lies outside and is not clipped
BOUNDS = {"mean_score": (80, 99), "sd_score": (0, 9.5), "mean_judge_range": (0, 19), "sd_totals": (0, 85.5),
          "gap12_per_judge": (0, 19), "gap34_per_judge": (0, 19), "mean_finalist_position": (2, 9),
          "W_finalists": (0, 1), "W_all": (0, 1), "radius": (0, 8)}
RADIUS_NONE = 99.0      # no tie in the whole simplex (delta >= J - 1): recorded as 99


def clipped_cov(t, l, u, lo, hi):
    """P(l <= clip(T, lo, hi) <= u): mass below lo sits at lo, mass above hi at hi."""
    up = 1.0 if u >= hi else float(t.cdf(u))
    dn = 0.0 if l <= lo else float(t.cdf(l))
    return up - dn


def cats(name):
    lo, hi = SUPPORT[name]
    return list(range(lo, hi + 1))


def to_cat(name, v):
    lo, hi = SUPPORT[name]
    return int(min(max(v, lo), hi))


def probs(name, values):
    c = cats(name)
    cnt = np.array([sum(to_cat(name, v) == k for v in values) for k in c], float)
    p = (cnt + 0.5) / (cnt.sum() + 0.5 * len(c))
    return {str(k): float(x) for k, x in zip(c, p)}


def set90(name, p):
    c = cats(name)
    pv = np.array([p[str(k)] for k in c])
    if name in NOMINAL:
        idx = np.argsort(-pv)
        chosen, tot = [], 0.0
        for i in idx:
            chosen.append(c[i]); tot += pv[i]
            if tot >= 0.9:
                break
        return sorted(chosen), float(tot)
    F = np.cumsum(pv)
    lo = c[int(np.searchsorted(F, 0.05 - 1e-12))]
    hi = c[int(np.searchsorted(F, 0.95 - 1e-12))]
    cov = float(sum(pv[i] for i, k in enumerate(c) if lo <= k <= hi))
    return [lo, hi], cov


def full(name, p):
    """uniform-vote probabilities on the whole support (impossible values, e.g. a margin of 8 of 9, get 0)."""
    return {str(k): float(p.get(str(k), 0.0)) for k in cats(name)}


def model_block(files):
    A, meta = [], []
    for f in files:
        z = np.load(f)
        assert list(z["names"]) == qty.FIRST_ROUND
        A.append(z["values"]); meta.append(json.loads(str(z["meta"])))
    A = np.vstack(A)
    out = dict(runs=meta, N=int(A.shape[0]), quantities={})
    for i, name in enumerate(qty.FIRST_ROUND):
        v = A[:, i]
        if name == "radius":
            v = np.where(np.isfinite(v), v, RADIUS_NONE)
        if name in CONT:
            qs = np.quantile(v, LEVELS)
            q05, q25, q50, q75, q95 = np.quantile(v, [0.05, 0.25, 0.5, 0.75, 0.95])
            cov = float(np.mean((v >= q05) & (v <= q95)))
            out["quantities"][name] = dict(kind="continuous", quantiles=[float(x) for x in qs],
                                           median=float(q50), i50=[float(q25), float(q75)],
                                           i90=[float(q05), float(q95)], coverage90=cov,
                                           mean=float(v.mean()), sd=float(v.std()))
        else:
            p = probs(name, v.astype(int))
            s, cov = set90(name, p)
            med = float(np.median(v))
            out["quantities"][name] = dict(kind="discrete", probs=p, set90=s, coverage90=cov, median=med,
                                           i50=[float(x) for x in np.quantile(v, [0.25, 0.75])],
                                           i90=[float(x) for x in np.quantile(v, [0.05, 0.95])])
    return out


def empirical_block(E):
    years = [str(y) for y in range(2017, 2026)]
    out = dict(years=years, quantities={}, values={})
    for name in qty.FIRST_ROUND + qty.FINAL:
        vals = [E[y][name] for y in years]
        if name == "radius":
            vals = [v if np.isfinite(v) else RADIUS_NONE for v in vals]
        out["values"][name] = vals
        if name in CONT:
            m, sd = float(np.mean(vals)), float(np.std(vals, ddof=1))
            scale = sd * np.sqrt(1 + 1 / len(vals))
            t = stats.t(df=len(vals) - 1, loc=m, scale=scale)
            lo, hi = BOUNDS.get(name, (-np.inf, np.inf))
            ppf = lambda l: float(np.clip(t.ppf(l), lo, hi))       # quantiles of the t value clipped to the range
            out["quantities"][name] = dict(kind="continuous", quantiles=[ppf(l) for l in LEVELS],
                                           median=ppf(0.5), i50=[ppf(0.25), ppf(0.75)],
                                           i90=[ppf(0.05), ppf(0.95)], coverage90=clipped_cov(t, ppf(0.05), ppf(0.95), lo, hi),
                                           ensemble=[float(x) for x in vals])
        else:
            p = probs(name, [int(x) for x in vals])
            s, cov = set90(name, p)
            out["quantities"][name] = dict(kind="discrete", probs=p, set90=s, coverage90=cov)
    out["nine_judges"] = {y: {k: E[y][k] for k in qty.FIRST_ROUND + qty.FINAL} for y in ("2015", "2024", "2025")}
    return out


def poisson_binomial_lower(ps, alpha=0.05):
    """Largest k with P(X < k) <= alpha for X = sum of independent Bernoulli(p_i)."""
    dist = np.zeros(len(ps) + 1); dist[0] = 1.0
    for p in ps:
        dist[1:] = dist[1:] * (1 - p) + dist[:-1] * p
        dist[0] *= (1 - p)
    cdf = np.cumsum(dist)
    k = 0
    while k + 1 <= len(ps) and cdf[k] <= alpha:
        k += 1
    return k, [float(x) for x in dist]


def main():
    out = sys.argv[1]
    rest = sys.argv[2:]
    cut = rest.index("--")
    base, anchor = rest[:cut], rest[cut + 1:]
    B = json.load(open("out/baselines.json"))
    F = dict(
        title="Pre-registered model and empirical predictions for the 2026 first round and final vote",
        frozen="2026-12-19", contest=dict(n=10, J=9, K=3),
        definitions="paper, Section 2; code: qty.py (first_round, observed, final_vote); files and SHA-256 in MANIFEST.sha256",
        labels={"sets_delta1": {"1": "0-1", "10": "10 or more"}, "winner_place": {"3": "3 or worse"},
                "condorcet": {"0": "none", "1": "first place", "2": "other act"}},
        levels=LEVELS, continuous=CONT, support={k: list(v) for k, v in SUPPORT.items()},
        radius_none_value=RADIUS_NONE,
        model=dict(base=model_block(base), anchor=model_block(anchor)),
        empirical=empirical_block(B["empirical"]),
        uniform=dict(quantities={k: dict(kind="discrete", probs=full(k, v), **dict(zip(("set90", "coverage90"), set90(k, full(k, v)))))
                                 for k, v in B["uniform"].items()}),
        scoring=dict(interval_alpha=0.1,
                     prob_floor="none. (M) and (E) probabilities are smoothed and positive on the support; (U) has "
                                "structural zeros (vote margin 8 of 9 votes is impossible) that are not smoothed: "
                                "a zero-probability outcome has log score +infinity; (U) applies only to nine single "
                                "votes among three finalists, otherwise VOID",
                     continuous_score="finite-grid average quantile score QS = 2 * mean_a rho_a(y - q_a) over the 199 "
                                      "levels (an approximation to the CRPS); interval score at alpha = 0.1",
                     lp_tolerance="sets_delta1: a set counts if the LP optimum margin exceeds 1e-9 (scipy HiGHS)",
                     environment=env()),
    )
    for setname in ("base", "anchor"):
        ps = [F["model"][setname]["quantities"][k]["coverage90"] for k in qty.FIRST_ROUND]
        k, dist = poisson_binomial_lower(ps)
        F["model"][setname]["coverage_reference"] = dict(
            m=len(ps), expected=float(sum(ps)), k_min_5pct=k, distribution=dist,
            note="hits of the 90% sets among the first-round quantities; independence assumed, so only a rough guide")
    ps = [F["empirical"]["quantities"][k]["coverage90"] for k in qty.FIRST_ROUND]
    k, dist = poisson_binomial_lower(ps)
    F["empirical"]["coverage_reference"] = dict(m=len(ps), expected=float(sum(ps)), k_min_5pct=k, distribution=dist,
                                                note="as for the model; nominal coverage of each (E) set")
    txt = json.dumps(F, indent=1)
    open(out, "w").write(txt)
    print("sha256", hashlib.sha256(txt.encode()).hexdigest())


if __name__ == "__main__":
    main()
