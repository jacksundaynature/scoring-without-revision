"""(2) Several strategic judges.

Scenarios (judges are the first ones of the panel; the others are honest):
  k1, k2, k3   1, 2 or 3 judges want T to advance;
  opp          judge 0 wants T to advance, judge 1 wants T not to advance;
  neg          judge 1 alone wants T not to advance (reference for opp);
  oppT, negT   as opp and neg, but judge 1 uses the mirror image of "T only" (-3 on T in the first round; in
               re-review -3 on T and +3 on the other re-reviewed acts), so the two judges' shifts do not cancel.
Every strategic judge uses the fixed policy "simple" of policy.py (no information needed): +3 on T and -3 on every
other act in the first round, +3 on T and -3 on the other re-reviewed acts in re-review; a judge who wants T not
to advance uses the mirror image (-3 on T, +3 on the others).  This policy was the one selected in (1) without a
budget (see section_sim2.md).
Measures, on the same contests and draws as honest scoring (paired): P(T advances); P(selected set != true top 3);
P(true best advances).  Target T: the act of true rank 4 (t4) or an act drawn uniformly (rand).
Usage: python3 run_coal.py N SEED target
"""
import sys, csv, os, time
import numpy as np
import mech, m1order as E
from policy import shifted

N, SEED, TGT = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
H = 2
GAMMAS = (0.0, 0.25, 0.5)
CFG = [("F1", {}), ("F2", {}), ("F3", dict(h=H)), ("F4", dict(h=H, b=1.0)), ("F4", dict(h=H, b=4.0)), ("F5", {})]
SCEN = {"honest": [], "k1": [(0, 1)], "k2": [(0, 1), (1, 1)], "k3": [(0, 1), (1, 1), (2, 1)],
        "opp": [(0, 1), (1, -1)], "neg": [(1, -1)], "oppT": [(0, 1), (1, -2)], "negT": [(1, -2)]}
TONLY = (3, 0, 0, 0, 3, 0)
SIMPLE = (3, 3, 2, 3, 3, 0)
n, BATCH = 10, 10000
t0 = time.time()


def label(f, kw):
    return f + ("" if not kw else "(" + ",".join(f"{k}={v:g}" for k, v in kw.items()) + ")")


acc = {}
for bi in range(N // BATCH):
    R = E.draw(BATCH, n, 7, SEED + 1000 * bi)
    rng = np.random.default_rng(SEED + 1000 * bi + 11)
    tr = np.argsort(np.argsort(-R["q"], 1), 1)
    T = (tr == 3).argmax(1) if TGT == "t4" else rng.integers(0, n, BATCH)
    rr = mech.rr_draws(rng, BATCH, 5, n)
    ar = np.arange(BATCH)
    for gamma in GAMMAS:
        FRs = {J: mech.first_round(R, J, gamma, 0.0) for J in (5, 7)}
        for fmt, kw in CFG:
            FR = FRs[mech.FORMATS[fmt][1]]
            for sc, js in SCEN.items():
                S1 = FR["S"]
                for j, sg in js:
                    S1 = shifted(S1, FR, T, SIMPLE if sg != -2 else TONLY, j=j, sign=max(sg, -1))
                mp = dict(js=[(j, max(sg, -1)) for j, sg in js], target=T, D=3) if js else None
                adv, _, _ = mech.run_format(fmt, S1, FR, R["q"], R["c"], R["u"], rr, gamma, 0.0, "review", manip=mp, **kw)
                x = np.stack([adv[ar, T], ~(adv == (tr < 3)).all(1), adv[tr == 0]]).astype(np.int8)
                acc.setdefault((gamma, label(fmt, kw), sc), []).append(x)
    print("batch", bi, round(time.time() - t0), "s", flush=True)

rows = []
se = lambda x: x.std(ddof=1) / np.sqrt(len(x))
for (gamma, lab, sc), L in acc.items():
    x = np.concatenate(L, 1).astype(float)
    h = np.concatenate(acc[(gamma, lab, "honest")], 1).astype(float)
    d = x - h
    rows.append(dict(gamma=gamma, format=lab, scenario=sc, p_T=f"{x[0].mean():.4f}", d_p_T=f"{d[0].mean():.4f}",
                     se_d_p_T=f"{se(d[0]):.4f}", wrong_top3=f"{x[1].mean():.4f}", d_wrong=f"{d[1].mean():.4f}",
                     se_d_wrong=f"{se(d[1]):.4f}", best_adv=f"{x[2].mean():.4f}", d_best=f"{d[2].mean():.4f}",
                     se_d_best=f"{se(d[2]):.4f}"))
# opp against k1 and against neg (paired)
for gamma in GAMMAS:
    for fmt, kw in CFG:
        lab = label(fmt, kw)
        g = lambda sc: np.concatenate(acc[(gamma, lab, sc)], 1).astype(float)[0]
        h, k1 = g("honest"), g("k1")
        for o, ng in (("opp", "neg"), ("oppT", "negT")):
            inter = (g(o) - h) - (k1 - h) - (g(ng) - h)
            rows.append(dict(gamma=gamma, format=lab, scenario=f"{o}-k1-{ng} (interaction)", p_T="", d_p_T=f"{inter.mean():.4f}",
                             se_d_p_T=f"{se(inter):.4f}", wrong_top3="", d_wrong="", se_d_wrong="", best_adv="",
                             d_best="", se_d_best=""))
fn = os.path.join("out", f"coal_{TGT}.csv")
with open(fn, "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print("N", N, "seed", SEED, "target", TGT, "->", fn, round(time.time() - t0), "s")
