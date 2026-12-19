"""Which judge-side mechanism reproduces the observed running-order pattern?

Validation quantities (NOT used in calibration), computed identically on the data and on
simulated data sets of the same design:
  V1 mean normalised rank (r-1)/(n-1) by position (0 = best; ranks of totals, ties averaged)
  V2 early-minus-late: mean normalised rank of positions 1-3 minus that of positions 4..n
  V3 mean within-contest Pearson correlation between position and rank
  V4 advancing acts in the first half (k <= floor(n/2)) and second half (k > ceil(n/2))
Reaction traces (2015-2025 cells, k >= 3), same definitions as the data summary:
  R1 slope of y = s_k - mean_{l<k} s_l on x = s_{k-1} - mean of the others at k-1
  R2 slope of y2 = s_k - mean of the others at k on x
  R3 mean within-contest correlation of position with the between-judge SD
Design: 2002-2025 = 11 contests with n=9 whose last act (the repechage winner, fixed last) is
excluded from all statistics (it is still ranked), and 9 contests with n=10 (2017-2025).
All simulated contests use J=7 and the 2017-2025 calibration; for the reaction traces only
contests with n=10 are used.  Model intervals: 2.5-97.5% over replicated data sets.

usage: python3 validate_order.py [replicates] [seed]
"""
import sys, csv, json, time
from collections import defaultdict
import numpy as np
import m1order as M

REPS = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 4242


# ---------------- data ----------------
def load_data(path="../M1DATA/data/m1_scores.csv", acts="../M1DATA/data/m1_acts.csv"):
    tot = defaultdict(float); cells = defaultdict(dict)
    for r in csv.DictReader(open(path, encoding="utf-8")):
        y = int(r["year"])
        if y < 2002 or r["judge"].startswith("一般"):
            continue
        tot[(y, int(r["order"]))] += int(r["score"])
        cells[(y, r["judge"])][int(r["order"])] = int(r["score"])
    rev = {}
    for r in csv.DictReader(open(acts, encoding="utf-8")):
        if int(r["year"]) >= 2002 and r["revival"] == "1":
            rev[int(r["year"])] = int(r["order"])
    years = sorted({y for y, _ in tot})
    contests = []
    for y in years:
        n = max(k for yy, k in tot if yy == y)
        T = np.array([tot[(y, k)] for k in range(1, n + 1)])
        fixed = rev[y] if y <= 2016 else None
        assert fixed is None or fixed == n
        contests.append((y, T, fixed))
    return contests, cells


def ranks(T):
    """1 = best, ties averaged."""
    n = len(T); r = np.empty(n)
    for i in range(n):
        r[i] = 1 + (T > T[i]).sum() + 0.5 * ((T == T[i]).sum() - 1)
    return r


def contest_stats(T, fixed):
    """per-contest pieces for V1-V4; fixed = 1-based position excluded (or None)."""
    n = len(T); r = ranks(T); nr = (r - 1) / (n - 1)
    keep = np.ones(n, bool)
    if fixed: keep[fixed - 1] = False
    pos = np.arange(1, n + 1)
    adv = r <= 3                       # official tie-break not used; random among exact ties (rare)
    first = (pos <= n // 2) & keep; second = (pos > (n + 1) // 2) & keep
    c = np.corrcoef(pos[keep], r[keep])[0, 1]
    return dict(nr=nr, keep=keep, corr=c, f_adv=adv[first].sum(), f_n=first.sum(),
                s_adv=adv[second].sum(), s_n=second.sum())


def zgap(S, fixed):
    """S (J, n) one contest: mean standardised own score at positions 1-3 minus at 4..n (fixed excluded)."""
    J, n = S.shape
    keep = np.ones(n, bool)
    if fixed: keep[fixed - 1] = False
    m = S[:, keep].mean(1, keepdims=True); sd = S[:, keep].std(1, keepdims=True)
    Z = (S - m) / np.where(sd > 0, sd, 1)
    e = Z[:, :3].mean(); l = Z[:, 3:][:, keep[3:]].mean()
    return e - l


def aggregate(stats_list, nmax=10):
    s = np.zeros(nmax); c = np.zeros(nmax)
    early, late = [], []
    for st in stats_list:
        n = len(st["nr"])
        for k in range(n):
            if st["keep"][k]:
                s[k] += st["nr"][k]; c[k] += 1
                (early if k < 3 else late).append(st["nr"][k])
    mr = s / np.maximum(c, 1)
    return dict(mr=mr, gap=np.mean(early) - np.mean(late), corr=np.mean([st["corr"] for st in stats_list]),
                first=(sum(st["f_adv"] for st in stats_list), sum(st["f_n"] for st in stats_list)),
                second=(sum(st["s_adv"] for st in stats_list), sum(st["s_n"] for st in stats_list)))


def reaction(S):
    """S: array (C, J, n) of one group of contests -> R1, R2 slopes, R3 mean corr."""
    xs, ys, y2s, cs = [], [], [], []
    C, J, n = S.shape
    for c in range(C):
        A = S[c]
        sds = A.std(0)
        if sds.std() > 0:
            cs.append(np.corrcoef(np.arange(n), sds)[0, 1])
        for j in range(J):
            oth = (A.sum(0) - A[j]) / (J - 1)
            for k in range(2, n):
                xs.append(A[j, k - 1] - oth[k - 1]); ys.append(A[j, k] - A[j, :k].mean()); y2s.append(A[j, k] - oth[k])
    xs, ys, y2s = map(np.array, (xs, ys, y2s))
    sl = lambda x, y: np.polyfit(x, y, 1)[0]
    return sl(xs, ys), sl(xs, y2s), float(np.nanmean(cs))


# ---------------- model ----------------
def load(name):
    p = dict(M.DEFAULT); p.update(json.load(open(f"calib_{name}.json"))); return p


def cfg(base, **kw):
    p = load(base); p.update(kw); return p


A0 = dict(disc="A", lam=0.25)         # the actual regime: scores shown after each act; lam consistent with the persistence trace
MECH = [
    ("null: R1 (no order mechanism)", cfg("base", rule="R1", **A0)),
    ("(i) irrevocability + consistency (R3 base)", cfg("base", **A0)),
    ("(i) R3 strict, coarse (theta=0, kappa x0.5)", cfg("base", theta=0.0, kappa=1.33, **A0)),
    ("(ii) low start eta=1.5 /k", cfg("anchor", **A0)),
    ("(ii) low start eta=3 /k", cfg("anchor", eta=3.0, **A0)),
    ("(ii) low start eta=1.5 for k<=3", cfg("anchor", eta_shape="step", eta_len=3, **A0)),
    ("(ii) low start eta=1 for k<=3", cfg("anchor", eta=1.0, eta_shape="step", eta_len=3, **A0)),
    ("(ii) low start eta=3 for k<=3", cfg("anchor", eta=3.0, eta_shape="step", eta_len=3, **A0)),
    ("(ii) low start eta=5 for k<=3", cfg("anchor", eta=5.0, eta_shape="step", eta_len=3, **A0)),
    ("(ii) low start eta=8 for k<=3", cfg("anchor", eta=8.0, eta_shape="step", eta_len=3, **A0)),
    ("(ii) R1 + low start eta=3 for k<=3", cfg("anchor", rule="R1", eta=3.0, eta_shape="step", eta_len=3, **A0)),
    ("(ii) R1 + low start eta=1 for k<=3", cfg("anchor", rule="R1", eta=1.0, eta_shape="step", eta_len=3, **A0)),
    ("(ii) R1 + low start eta=1.5 for k<=3", cfg("anchor", rule="R1", eta=1.5, eta_shape="step", eta_len=3, **A0)),
    ("(ii) R3 weak (theta=0.5) + eta=2 for k<=3", cfg("anchor", theta=0.5, eta=2.0, eta_shape="step", eta_len=3, **A0)),
    ("(iii) learning the field level", cfg("learn", **A0)),
    ("(iii) learning, strong (lam0=1, delta=1)", cfg("learn", lam0=1.0, delta=1.0, **A0)),
    ("(iv) conformity: level+spread lam=1", cfg("base", disc="A", lam=1.0, spread=True)),
    ("(iv) level only lam=0.25", cfg("base", disc="A", lam=0.25)),
    ("(iv) level only lam=1", cfg("base", disc="A", lam=1.0)),
    ("(iv) no reaction (lam=0) = regime N", cfg("base", disc="A", lam=0.0)),
    ("full: (i)+(ii)+(iii), eta=1.5 /k", cfg("full", **A0)),
    ("HEAP, distance tie", cfg("base", rule="HEAP", **A0)),
    ("HEAP, block tie (paper rule)", cfg("base", rule="HEAP", tie="block", **A0)),
]


def simulate_design(p, reps, seed):
    """reps data sets, each of 11 contests n=9 (last excluded) + 9 contests n=10."""
    out = []
    p9 = dict(p, n=9); p10 = dict(p, n=10)
    R9 = M.draw(11 * reps, 9, p["J"], seed); R10 = M.draw(9 * reps, 10, p["J"], seed + 1)
    S9 = M.simulate(p9, R9)["S"]; S10 = M.simulate(p10, R10)["S"]
    T9 = S9.sum(1) + 1e-3 * R9["u"]; T10 = S10.sum(1) + 1e-3 * R10["u"]   # tiny jitter: random tie-break
    for r in range(reps):
        sts = [contest_stats(T9[11 * r + i], 9) for i in range(11)] + [contest_stats(T10[9 * r + i], None) for i in range(9)]
        a = aggregate(sts)
        a["zgap"] = np.mean([zgap(S9[11 * r + i], 9) for i in range(11)] + [zgap(S10[9 * r + i], None) for i in range(9)])
        out.append(a)
    return out, S10


if __name__ == "__main__":
    t0 = time.time()
    contests, cells = load_data()
    dat = aggregate([contest_stats(T, f) for _, T, f in contests])
    zg = []
    for y, T, f in contests:
        js = sorted(j for (yy, j) in cells if yy == y)
        A = np.array([[cells[(y, j)][k] for k in sorted(cells[(y, j)])] for j in js], float)
        zg.append(zgap(A, f))
    dat["zgap"] = float(np.mean(zg))
    # data reaction traces for 2015-2025 (n=10 years 2017-2025 and n=9 years 2015-2016 are mixed in the data summary;
    # here we recompute on 2017-2025 only, J = 7 or 9)
    groups = defaultdict(list)
    for (y, j), d in cells.items():
        if y >= 2017:
            groups[y].append([d[k] for k in sorted(d)])
    xs, ys, y2s, cs = [], [], [], []
    for y, A in groups.items():
        A = np.array(A, float); J, n = A.shape
        cs.append(np.corrcoef(np.arange(n), A.std(0))[0, 1])
        for j in range(J):
            oth = (A.sum(0) - A[j]) / (J - 1)
            for k in range(2, n):
                xs.append(A[j, k - 1] - oth[k - 1]); ys.append(A[j, k] - A[j, :k].mean()); y2s.append(A[j, k] - oth[k])
    dr = (np.polyfit(xs, ys, 1)[0], np.polyfit(xs, y2s, 1)[0], np.mean(cs))
    print(f"replicated data sets per mechanism: {REPS} (each 11 contests n=9 + 9 contests n=10), seed {SEED}\n")
    print("## Data (2002-2025, fixed-last repechage acts of 2002-2016 excluded)")
    print("mean normalised rank by position:", " ".join(f"{v:.3f}" for v in dat["mr"]))
    print(f"early(1-3) minus late(4..n): {dat['gap']:+.3f}; mean corr(position, rank): {dat['corr']:+.3f}; "
          f"advancing first half {dat['first'][0]}/{dat['first'][1]}, second half {dat['second'][0]}/{dat['second'][1]}")
    print(f"standardised own-score gap, positions 1-3 minus 4..n (per judge, then averaged): {dat['zgap']:+.3f}")
    print(f"reaction traces 2017-2025: R1 slope {dr[0]:+.3f}, R2 slope {dr[1]:+.3f}, R3 corr(position, between-judge SD) {dr[2]:+.3f}\n")

    print("## Model vs data: shape and size of the order pattern")
    print("| mechanism (regime A unless stated) | rank pos1 | pos2 | pos3 | pos4-10 mean | early-late gap [95%] | P(gap >= data) | corr [95%] | P(corr <= data) | first-half adv / second-half adv (data 20/89, 26/78) | score z-gap early-late [95%] |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    rows_r = []
    for lab, p in MECH:
        reps, S10 = simulate_design(p, REPS, SEED)
        mr = np.mean([r["mr"] for r in reps], 0)
        gap = np.array([r["gap"] for r in reps]); cor = np.array([r["corr"] for r in reps])
        fa = np.mean([r["first"][0] / r["first"][1] for r in reps]); sa = np.mean([r["second"][0] / r["second"][1] for r in reps])
        g_lo, g_hi = np.percentile(gap, [2.5, 97.5]); c_lo, c_hi = np.percentile(cor, [2.5, 97.5])
        print(f"| {lab} | {mr[0]:.3f} | {mr[1]:.3f} | {mr[2]:.3f} | {mr[3:].mean():.3f} | {gap.mean():+.3f} [{g_lo:+.3f}, {g_hi:+.3f}] | "
              f"{(gap >= dat['gap']).mean():.3f} | {cor.mean():+.3f} [{c_lo:+.3f}, {c_hi:+.3f}] | {(cor <= dat['corr']).mean():.3f} | "
              f"{fa*89:.1f}/89, {sa*78:.1f}/78 | {np.mean([r['zgap'] for r in reps]):+.3f} [{np.percentile([r['zgap'] for r in reps], 2.5):+.3f}, {np.percentile([r['zgap'] for r in reps], 97.5):+.3f}] |", flush=True)
        blocks = np.array([reaction(S10[9 * b:9 * b + 9]) for b in range(REPS)])
        rows_r.append((lab, blocks.mean(0), np.percentile(blocks, 2.5, 0), np.percentile(blocks, 97.5, 0)))
    print(f"\n(zero exceedances in {REPS} replicates: one-sided 95% upper bound {1-0.05**(1/REPS):.5f})")
    print(f"\n(data: pos1 {dat['mr'][0]:.3f}, pos2 {dat['mr'][1]:.3f}, pos3 {dat['mr'][2]:.3f}, pos4-10 {dat['mr'][3:].mean():.3f}, gap {dat['gap']:+.3f}, corr {dat['corr']:+.3f})")
    print("\n## Reaction traces (model: mean [95%] over blocks of 9 contests n=10, J=7; data 2017-2025)")
    print("| mechanism | R1 slope (data %+.3f) | R2 slope (data %+.3f) | R3 corr (data %+.3f) |" % dr)
    print("|---|---|---|---|")
    for lab, m_, lo, hi in rows_r:
        print(f"| {lab} | " + " | ".join(f"{m_[i]:+.3f} [{lo[i]:+.3f}, {hi[i]:+.3f}]" for i in range(3)) + " |")
    print(f"\nelapsed {time.time()-t0:.0f}s")
