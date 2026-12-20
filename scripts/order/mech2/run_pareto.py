"""(4) Format variants: accuracy, position effect and the gain from misreporting, and their Pareto front.

Variants (5 judges in the first round, re-review by the same 5 judges in running order, at most 70 scorings):
  rset = (lo, hi): the acts at provisional places lo..hi are re-reviewed; the places before lo advance; of the
         re-reviewed acts the 3 - (lo - 1) with the largest sums advance.  (2,5) is F2-F4; also (3,4), (2,4),
         (1,4), (3,6).
  trigger: always (F2-type), or provisional 3rd-4th gap <= h + 1/2 + b * Laplace, h in {0..4}, b in {0,.5,1,2,4}
         (b = 0 and h = 2 is F3; b = 1, 4 and h = 2 are F4).
  F1 (7 x 10, no re-review) is the reference.
Measures (gamma in {0, 0.25, 0.5}):
  err   P(selected set != true top 3), random fields, N_A contests (seed SEED);
  F     position effect on the fixed field as in sim/ (one act, two positions chosen on one half of N_F contests,
        re-estimated on the other half; seed SEED + 500000);
  gain  gain in P(T advances), T = act of true rank 4, of the fixed policy "simple" of policy.py (one judge),
        paired with honest scoring, N_G contests (seed SEED + 900000).
Usage: python3 run_pareto.py N_A N_F N_G SEED
"""
import sys, csv, os, time
import numpy as np
from statistics import NormalDist
import mech, m1order as E
from policy import shifted

N_A, N_F, N_G, SEED = (int(a) for a in sys.argv[1:5])
GAMMAS = (0.0, 0.25, 0.5)
SETS = [(2, 5), (3, 4), (2, 4), (1, 4), (3, 6)]
TRIG = [None] + [(h, b) for h in range(5) for b in (0.0, 0.5, 1.0, 2.0, 4.0)]
CFG = [("F1", None, None)] + [("G", s, t) for s in SETS for t in TRIG]
SIMPLE = (3, 3, 2, 3, 3, 0)
n, BATCH = 10, 50000
QF = np.array([NormalDist().inv_cdf((i - 0.5) / 10) for i in range(10, 0, -1)])
t0 = time.time()


def label(fmt, s, t):
    if fmt == "F1":
        return "F1"
    return f"set{s[0]}-{s[1]}," + ("always" if t is None else f"h={t[0]},b={t[1]:g}")


def run(fmt, s, t, S1, FR, R, rr, gamma, manip=None):
    if fmt == "F1":
        kw = {}
    else:
        kw = dict(rset=s, h=None if t is None else t[0], b=None if t is None else t[1])
    adv, trig, _ = mech.run_format(fmt, S1, FR, R["q"], R["c"], R["u"], rr, gamma, 0.0, "review", manip=manip, **kw)
    return adv, trig


def batches(N, seed, fixed, tgt=False):
    done, bi = 0, 0
    while done < N:
        B = min(BATCH, N - done)
        R = E.draw(B, n, 7, seed + 1000 * bi)
        rng = np.random.default_rng(seed + 1000 * bi + 7)
        rr = mech.rr_draws(rng, B, 5, n)
        perm = None
        if fixed:
            perm = np.argsort(rng.random((B, n)), 1)
            R["q"] = QF[perm]
        yield R, rr, perm
        done += B; bi += 1


stat = {}
for gamma in GAMMAS:
    # (A) and trigger rate
    for R, rr, _ in batches(N_A, SEED, False):
        FRs = {J: mech.first_round(R, J, gamma, 0.0) for J in (5, 7)}
        tr = np.argsort(np.argsort(-R["q"], 1), 1)
        for fmt, s, t in CFG:
            FR = FRs[7 if fmt == "F1" else 5]
            adv, trig = run(fmt, s, t, FR["S"], FR, R, rr, gamma)
            st = stat.setdefault((gamma, label(fmt, s, t)), dict(w=0, tr=0, cnt=np.zeros((2, n, n)), hit=np.zeros((2, n, n)), g=[]))
            st["w"] += (~(adv == (tr < 3)).all(1)).sum(); st["tr"] += trig.sum()
    print("A", gamma, round(time.time() - t0), flush=True)
    # (F)
    done = 0
    for R, rr, perm in batches(N_F, SEED + 500000, True):
        FRs = {J: mech.first_round(R, J, gamma, 0.0) for J in (5, 7)}
        half = (np.arange(done, done + len(perm)) >= N_F // 2).astype(int)
        for fmt, s, t in CFG:
            FR = FRs[7 if fmt == "F1" else 5]
            adv, _ = run(fmt, s, t, FR["S"], FR, R, rr, gamma)
            st = stat[(gamma, label(fmt, s, t))]
            for hf in (0, 1):
                m = half == hf
                P, A = perm[m], adv[m]
                for k in range(n):
                    np.add.at(st["cnt"][hf], (P[:, k], k), 1)
                    np.add.at(st["hit"][hf], (P[:, k], k), A[:, k])
        done += len(perm)
    print("F", gamma, round(time.time() - t0), flush=True)
    # gain of the simple policy
    for R, rr, _ in batches(N_G, SEED + 900000, False):
        FRs = {J: mech.first_round(R, J, gamma, 0.0) for J in (5, 7)}
        tr = np.argsort(np.argsort(-R["q"], 1), 1)
        T = (tr == 3).argmax(1)
        ar = np.arange(len(T))
        for fmt, s, t in CFG:
            FR = FRs[7 if fmt == "F1" else 5]
            a0, _ = run(fmt, s, t, FR["S"], FR, R, rr, gamma)
            S1 = shifted(FR["S"], FR, T, SIMPLE)
            a1, _ = run(fmt, s, t, S1, FR, R, rr, gamma, manip=dict(j=0, target=T, D=3))
            stat[(gamma, label(fmt, s, t))]["g"].append(a1[ar, T].astype(np.int8) - a0[ar, T])
    print("G", gamma, round(time.time() - t0), flush=True)

rows = []
for (gamma, lab), st in stat.items():
    p = st["hit"] / st["cnt"]
    i = (p[0].max(1) - p[0].min(1)).argmax(); k1, k2 = p[0][i].argmax(), p[0][i].argmin()
    F_cv = p[1][i, k1] - p[1][i, k2]
    seF = np.sqrt(sum(p[1][i, k] * (1 - p[1][i, k]) / st["cnt"][1][i, k] for k in (k1, k2)))
    g = np.concatenate(st["g"]).astype(float)
    err = st["w"] / N_A
    used = 70 if lab == "F1" else 50 + 5 * (int(lab[5]) - int(lab[3]) + 1) * st["tr"] / N_A
    rows.append(dict(gamma=gamma, format=lab, err=f"{err:.4f}", se_err=f"{np.sqrt(err * (1 - err) / N_A):.4f}",
                     F_cv=f"{F_cv:.4f}", se_F=f"{seF:.4f}", gain=f"{g.mean():.4f}",
                     se_gain=f"{g.std(ddof=1) / np.sqrt(len(g)):.4f}", trigger=f"{st['tr'] / N_A:.4f}",
                     scorings=f"{used:.2f}"))
fn = os.path.join("out", "pareto.csv")
with open(fn, "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print("N_A", N_A, "N_F", N_F, "N_G", N_G, "seed", SEED, "->", fn, round(time.time() - t0), "s")
