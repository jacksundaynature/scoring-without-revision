"""Section 12.11, part B: style types and their sequence.

Each act has a type g in {0, 1, ...}.  Four separate mechanisms (one at a time), all judges alike:
  (P) precision : judge noise follows an AR(1) chain inside a run of equal types:
                  e'_k = rho e'_{k-1} + sqrt(1-rho^2) e_k if g_k = g_{k-1}, else e'_k = e_k (e'_1 = e_1).
  (C) contrast  : x'_k = x_k + gamma (x_k - x_prev), x_prev = the judge's raw perception of the most
                  recent earlier act of the same type (no change if there is none).
  (F) fatigue   : target shift -dF * r_k, r_k = number of immediately preceding acts of the same type.
  (V) novelty   : target shift +dV if k >= 2 and g_k != g_{k-1}.
Scoring as in m1order.py (base set, R3 unless stated, regime N unless stated).

Experiments
  B1 focal act at position 7 with quality q* = 0.52 (about the midpoint of the expected 3rd and 4th
     of ten N(0,1)); arrangement c = 0..3: positions 7-c..6 have the focal's type, position 6-c the
     other type; all other types i.i.d. equiprobable (two types); other qualities i.i.d. N(0,1).
     Output: focal mean score per judge, P(focal advances), P(focal tied with an earlier own score),
     each relative to c = 0, with SE from paired differences (same draws for every c).
  B2 two equiprobable i.i.d. types, natural contests: Pi(1), Pi(10), D_adv, exact top 3.
  B3 power: 21 contests x 10 acts, J=7, regime A lam=0.25, R3 base; types i.i.d. with the category
     shares of the data's broad scheme (A .135, B .147, C .481, mixed .237 among known; unknown with
     probability .216, pairs with an unknown type are dropped) or of its main scheme (A/B known with
     probability .221).  Statistic: mean z of acts whose previous act has the same known type minus
     that of acts whose previous act has a different known type, z = score standardised within
     judge-contest (population SD) and averaged over judges (as in the data summary).  Two-sided test
     at 5% using the 2.5/97.5% quantiles of the statistic simulated with no style effect.
usage: python3 style.py SUITE [N] [seed]    SUITE in B1 B2 B3
"""
import sys, json, time
import numpy as np
import m1order as M


def load(name):
    p = dict(M.DEFAULT); p.update(json.load(open(f"calib_{name}.json"))); return p


def perceptions(p, R, g, mech, par):
    """Perceptions X (N,J,n) and target shifts tadd (N,J,n) for types g (N,n)."""
    N, J, n = R["e"].shape
    common = R["q"] + p["tau"] * R["c"] + p["delta"] * R["d"][:, None]
    e = R["e"].copy()
    same = np.zeros((N, n), bool); same[:, 1:] = g[:, 1:] == g[:, :-1]
    if mech == "P" and par > 0:
        for k in range(1, n):
            s = same[:, k][:, None]
            e[:, :, k] = np.where(s, par * e[:, :, k - 1] + np.sqrt(1 - par ** 2) * R["e"][:, :, k], R["e"][:, :, k])
    X = common[:, None, :] + p["sigma"] * e
    if mech == "C" and par > 0:
        X0 = X.copy()
        for k in range(1, n):
            prev = np.full(N, -1)
            for l in range(k):
                prev = np.where(g[:, l] == g[:, k], l, prev)
            has = prev >= 0
            xp = X0[np.arange(N), :, np.maximum(prev, 0)]
            X[:, :, k] = np.where(has[:, None], X0[:, :, k] + par * (X0[:, :, k] - xp), X0[:, :, k])
    tadd = np.zeros((N, J, n))
    if mech == "F" and par != 0:
        r = np.zeros((N, n))
        for k in range(1, n):
            r[:, k] = np.where(same[:, k], r[:, k - 1] + 1, 0)
        tadd -= par * r[:, None, :]
    if mech == "V" and par != 0:
        sw = np.zeros((N, n)); sw[:, 1:] = ~same[:, 1:]
        tadd += par * sw[:, None, :]
    return X, tadd


def run(p, R, g, mech, par):
    X, tadd = perceptions(p, R, g, mech, par)
    R2 = dict(R); R2["X"] = X; R2["tadd"] = tadd
    return M.simulate(p, R2)["S"]


GRID = dict(P=[0.0, 0.3, 0.6, 0.9], C=[0.0, 0.1, 0.25, 0.5], F=[0.0, 0.25, 0.5, 1.0], V=[0.0, 0.25, 0.5, 1.0])
NAMES = dict(P="precision rho", C="contrast gamma", F="fatigue dF", V="novelty dV")


def B1(N, seed):
    K = 7; QSTAR = 0.52
    R = M.draw(N, 10, 7, seed)
    R["q"] = R["q"].copy(); R["q"][:, K - 1] = QSTAR
    gbase = (R["v"][:, 0, :] < 0.5).astype(int)          # i.i.d. types from the uniform draws v
    for rule in ("R3", "R1"):
        p = load("base"); p["rule"] = rule
        print(f"### B1, rule {rule}: focal at k=7, q*={QSTAR}; differences c - (c=0), SE in parentheses")
        print("| mechanism | parameter | c | d mean score/judge | d P(advance) | d P(tied with earlier own) | P(advance) at c=0 |")
        print("|---|---|---|---|---|---|---|")
        for mech in "PCFV":
            for par in GRID[mech][1:]:
                ref = None
                for c in range(4):
                    g = gbase.copy(); g[:, K - 1] = 0
                    for l in range(K - 1 - c, K - 1): g[:, l] = 0
                    g[:, K - 2 - c] = 1
                    S = run(p, R, g, mech, par)
                    T = S.sum(1) + 0.5 * R["u"]
                    adv = (np.argsort(np.argsort(-T, 1), 1)[:, K - 1] < 3).astype(float)
                    sc = S[:, :, K - 1].mean(1)
                    tie = (S[:, :, :K - 1] == S[:, :, K - 1:K]).any(-1).mean(1)
                    if ref is None:
                        ref = (sc, adv, tie); print(f"| {NAMES[mech]} | {par} | 0 | — | — | — | {adv.mean():.4f} |"); continue
                    ds, da, dt = sc - ref[0], adv - ref[1], tie - ref[2]
                    se = lambda x: x.std() / np.sqrt(N)
                    print(f"| {NAMES[mech]} | {par} | {c} | {ds.mean():+.4f} ({se(ds):.4f}) | {da.mean():+.4f} ({se(da):.4f}) | {dt.mean():+.4f} ({se(dt):.4f}) | |", flush=True)
        print()


def B2(N, seed):
    R = M.draw(N, 10, 7, seed)
    g = (R["v"][:, 0, :] < 0.5).astype(int)
    for rule in ("R0", "R1", "R3"):
        p = load("base"); p["rule"] = rule
        print(f"### B2, rule {rule}: two equiprobable i.i.d. types")
        print("| mechanism | parameter | Pi(1) | Pi(2) | Pi(10) | D_adv | exact top 3 |")
        print("|---|---|---|---|---|---|---|")
        for mech in "PCFV":
            for par in [GRID[mech][0], GRID[mech][2], GRID[mech][3]] if mech in "PC" else [0.0, 0.5, 1.0]:
                if par == 0 and mech != "P": continue
                S = run(p, R, g, mech, par)
                T = S.sum(1) + (0.5 * R["u"] if rule != "R0" else 0.0)
                adv, win, tr = M.outcomes(S if rule != "R0" else S, dict(R, u=R["u"] if rule != "R0" else np.zeros_like(R["u"])))
                pt = M.position_table(adv, win, tr, ranks=(3, 4))
                d3 = pt[("adv", 3)][0][9] - pt[("adv", 3)][0][0]; d4 = pt[("adv", 4)][0][9] - pt[("adv", 4)][0][0]
                ex = M.summary_metrics(adv, win, tr)["exact"].mean()
                pi = pt[("adv", "all")][0]
                lab = NAMES[mech] if par else "none"
                print(f"| {lab} | {par} | {pi[0]:.4f} | {pi[1]:.4f} | {pi[9]:.4f} | {(d3+d4)/2:+.4f} | {ex:.4f} |", flush=True)
        print("(SE of Pi(k) about 0.0010; of D_adv about 0.0034)\n")


def zstat(S, g, known):
    """Mean z (same previous known type) minus mean z (different previous known type), pooled over contests."""
    mu = S.mean(-1, keepdims=True); sd = S.std(-1, keepdims=True); sd = np.where(sd > 0, sd, 1.0)
    z = ((S - mu) / sd).mean(1)                       # (C, n)
    ok = np.zeros_like(known); ok[:, 1:] = known[:, 1:] & known[:, :-1]
    same = np.zeros_like(known); same[:, 1:] = g[:, 1:] == g[:, :-1]
    a, b = ok & same, ok & ~same
    if a.sum() == 0 or b.sum() == 0:
        return np.nan, a.sum(), b.sum()
    return z[a].mean() - z[b].mean(), a.sum(), b.sum()


def B3(reps, seed):
    C = 21
    for rule in ("R3", "R1"):
        p = load("base"); p.update(disc="A", lam=0.25, rule=rule)
        B3rule(reps, seed, C, p)


def B3rule(reps, seed, C, p):
    schemes = dict(broad=(np.array([0.135, 0.147, 0.481, 0.237]), 0.216), main=(np.array([0.48, 0.52]), 0.779))
    print(f"\n### B3 power: {C} contests x 10 acts, J=7, rule {p['rule']} (base set), regime A lam=0.25; {reps} simulated data sets per cell, seed {seed}")
    for sch, (probs, punk) in schemes.items():
        R = M.draw(C * reps, 10, 7, seed)
        rng = np.random.default_rng(seed + 1)
        g = rng.choice(len(probs), size=(C * reps, 10), p=probs)
        known = rng.random((C * reps, 10)) >= punk
        res = {}
        for mech, pars in (("F", [0.0, 0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 6.0]), ("V", [0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 6.0])):
            for par in pars:
                S = run(p, R, g, mech, par)
                st = np.array([zstat(S[C * r:C * r + C], g[C * r:C * r + C], known[C * r:C * r + C])[0] for r in range(reps)])
                res[(mech, par)] = st
        null = res[("F", 0.0)]
        lo, hi = np.nanpercentile(null, [2.5, 97.5])
        npairs = np.mean([zstat(np.zeros((C, 7, 10)) + np.arange(10), g[C * r:C * r + C], known[C * r:C * r + C])[1:] for r in range(50)], 0)
        print(f"\nscheme {sch}: mean known pairs per data set: same {npairs[0]:.1f}, different {npairs[1]:.1f}; "
              f"null statistic mean {np.nanmean(null):+.3f}, 2.5-97.5% [{lo:+.3f}, {hi:+.3f}]; "
              f"undefined (no same or no different pair) in {int(np.isnan(null).sum())}/{reps} null data sets: "
              f"dropped for the critical values, counted as non-rejection for power")
        print("| mechanism | effect (points per judge) | mean statistic | power |")
        print("|---|---|---|---|")
        for (mech, par), st in res.items():
            if par == 0: continue
            pw = np.mean((st < lo) | (st > hi))
            print(f"| {NAMES[mech]} | {par} | {np.nanmean(st):+.3f} | {pw:.3f} |", flush=True)


if __name__ == "__main__":
    t0 = time.time()
    suite = sys.argv[1]
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 200000
    seed = int(sys.argv[3]) if len(sys.argv) > 3 else 2851103
    print(f"suite {suite}, N={N}, seed {seed}\n")
    dict(B1=B1, B2=B2, B3=B3)[suite](N, seed)
    print(f"elapsed {time.time()-t0:.0f}s")
