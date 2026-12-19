"""Section 12.11, part A: scale of the 3rd-4th score gap, the quality difference behind a given gap,
and a model counterfactual at a 1-point boundary.

Natural contests (qualities i.i.d. N(0,1)), n=10, J=7, regime A with lam=0.25 (the timing of the
motivating contest; lam illustrative).  "3rd" and "4th" are by total score (random tie-break u).
  gap      = integer total of 3rd minus total of 4th (points), per judge = gap / 7
  Delta    = q(act ranked 3rd) - q(act ranked 4th)   (quality SD units; negative = order reversed)
  swap     : the two acts' act-level draws (q, c, e, u) are exchanged between their positions and the
             whole contest is scored again; we record whether the act that was 4th now advances.
Data (read only): ../../outputs/data/empirical_top.csv, gap_per_judge for 2017-2025 (calibration years).
usage: python3 gap_data.py [N] [seed]
"""
import sys, json, csv, time
import numpy as np
import m1order as M

N = int(sys.argv[1]) if len(sys.argv) > 1 else 200000
SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 2851102
A0 = dict(disc="A", lam=0.25)
STEP = dict(eta_shape="step", eta_len=3)
MECH = [
    ("R1, regime N", "base", dict(rule="R1")),
    ("R3 base, regime N", "base", dict(rule="R3")),
    ("R1, no low start", "base", dict(rule="R1", **A0)),
    ("R3 base", "base", dict(rule="R3", **A0)),
    ("R3 theta=0.5 + step eta=2 (not rejected)", "anchor", dict(rule="R3", theta=0.5, eta=2.0, **STEP, **A0)),
    ("R1 + step eta=1.5 (gap-matched)", "anchor", dict(rule="R1", eta=1.5, **STEP, **A0)),
    ("HEAP-b", "base", dict(rule="HEAP", tie="block", **A0)),
]


def load(name):
    p = dict(M.DEFAULT); p.update(json.load(open(f"calib_{name}.json"))); return p


def rank34(S, u):
    T = S.sum(1)
    order = np.argsort(-(T + 0.5 * u), axis=1)
    i3, i4 = order[:, 2], order[:, 3]
    r = np.arange(S.shape[0])
    return i3, i4, T[r, i3] - T[r, i4]


def swapped(R, idx, i3, i4):
    R2 = {}
    r = np.arange(len(idx))
    for k, v in R.items():
        v = v[idx].copy()
        if k in ("q", "c", "u"):
            a, b = v[r, i3].copy(), v[r, i4].copy(); v[r, i3], v[r, i4] = b, a
        elif k in ("e", "v"):
            a, b = v[r, :, i3].copy(), v[r, :, i4].copy(); v[r, :, i3], v[r, :, i4] = b, a
        R2[k] = v
    return R2


if __name__ == "__main__":
    t0 = time.time()
    data = [float(r["gap_per_judge"]) for r in csv.DictReader(open("../../outputs/data/empirical_top.csv")) if 2017 <= int(r["year"]) <= 2025]
    print(f"data 2017-2025: per-judge 3rd-4th gap, n={len(data)}: sorted {sorted(data)}; median {np.median(data):.3f}; "
          f"share <= 1/7 point per judge: {np.mean(np.array(data) <= 1/7 + 1e-9):.3f}; share <= 3/7: {np.mean(np.array(data) <= 3/7 + 1e-9):.3f}\n")
    R = M.draw(N, 10, 7, SEED)
    print("## Model: gap distribution and the quality difference behind it (N =", N, ", seed", SEED, ")")
    print("| mechanism | median gap/judge | P(gap<=1 pt) | P(gap<=3 pt) | P(Delta<0) all | E[Delta] all | E[Delta] gap<=1 | P(Delta<0) gap<=1 | E[Delta] gap 2-4 | E[Delta] gap 5-9 | E[Delta] gap>=10 |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    swaps = []
    for lab, base, kw in MECH:
        p = load(base); p.update(kw)
        S = M.simulate(p, R)["S"]
        i3, i4, g = rank34(S, R["u"])
        r = np.arange(N)
        D = R["q"][r, i3] - R["q"][r, i4]
        sel = lambda m: (D[m].mean(), (D[m] < 0).mean(), m.sum())
        m1 = g <= 1; m24 = (g >= 2) & (g <= 4); m59 = (g >= 5) & (g <= 9); m10 = g >= 10
        print(f"| {lab} | {np.median(g)/7:.3f} | {m1.mean():.3f} | {(g<=3).mean():.3f} | {(D<0).mean():.3f} | {D.mean():.3f} | "
              f"{D[m1].mean():.3f} | {(D[m1]<0).mean():.3f} | {D[m24].mean():.3f} | {D[m59].mean():.3f} | {D[m10].mean():.3f} |", flush=True)
        idx = np.where(m1)[0]
        R2 = swapped(R, idx, i3[idx], i4[idx])
        S2 = M.simulate(p, R2)["S"]
        T2 = S2.sum(1) + 0.5 * R2["u"]
        rk2 = np.argsort(np.argsort(-T2, axis=1), axis=1)
        rr = np.arange(len(idx))
        four_in = rk2[rr, i3[idx]] < 3          # the former 4th act now sits at the former 3rd's position
        three_out = rk2[rr, i4[idx]] >= 3
        early = (np.minimum(i3[idx], i4[idx]) < 3)
        swaps.append((lab, len(idx), four_in.mean(), np.sqrt(four_in.mean() * (1 - four_in.mean()) / len(idx)),
                      three_out.mean(), early.mean(), four_in[early].mean() if early.any() else np.nan,
                      four_in[~early].mean()))
    print("\n## Model counterfactual at a boundary with total gap <= 1 point: swap the running positions of the 3rd and 4th")
    print("| mechanism | contests with gap<=1 | P(former 4th advances after swap) (SE) | P(former 3rd drops) | share with one of them at k<=3 | P(change) if one at k<=3 | P(change) otherwise |")
    print("|---|---|---|---|---|---|---|")
    for s in swaps:
        print(f"| {s[0]} | {s[1]} | {s[2]:.3f} ({s[3]:.3f}) | {s[4]:.3f} | {s[5]:.3f} | {s[6]:.3f} | {s[7]:.3f} |")
    print(f"\nelapsed {time.time()-t0:.0f}s")
