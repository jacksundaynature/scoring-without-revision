"""Order effects, disclosure regimes and revision in the calibrated model.

usage: python3 experiments.py SUITE [N] [seed]
Every configuration of a suite uses the same random inputs (common random numbers), so
differences between configurations are paired.  Prints, per configuration:
  P_r(k)  = P(act of true rank r reaches the top 3 | it performs k-th), r = 1, 3, 4
  W_1(k)  = P(true best act has the highest total | it performs k-th)
  Pi(k)   = P(act performing k-th reaches the top 3)  (0.3 without order effects)
  D_r     = P_r(10) - P_r(1), and the summary accuracy measures.
Then paired differences against the suite's reference configuration.
"""
import sys, json, time
import numpy as np
import m1order as M


def load(name):
    p = dict(M.DEFAULT)
    p.update(json.load(open(f"calib_{name}.json")))
    return p


def cfg(base, **kw):
    p = load(base); p.update(kw); return p


def suites():
    S = {}
    S["sources"] = [  # sources of the order effect
        ("R1 absolute (base params)", cfg("base", rule="R1")),
        ("R3 consistent, theta fitted = base", cfg("base")),
        ("R3 strict (theta=0)", cfg("base", theta=0.0)),
        ("R3 weak order only (theta=inf)", cfg("base", theta=1e9)),
        ("R3 cap 100 instead of 99", cfg("base", Hi=100)),
        ("R3 wide scale 50..100", cfg("base", Lo=50, Hi=100)),
        ("R1 + low start (eta=1.5)", cfg("anchor", rule="R1")),
        ("R3 + low start = anchor", cfg("anchor")),
        ("R1 + learning (lam0=2, delta=.5)", cfg("learn", rule="R1")),
        ("R3 + learning = learn", cfg("learn")),
        ("full = R3 + low start + learning", cfg("full")),
        ("HEAP rank-only (paper, heap-low)", cfg("base", rule="HEAP")),
        ("MID rank-only (midpoint)", cfg("base", rule="MID")),
    ]
    S["disclosure"] = [
        ("N  (base)", cfg("base")),
        ("A  level, lam=0.5", cfg("base", disc="A", lam=0.5)),
        ("A  level, lam=1", cfg("base", disc="A", lam=1.0)),
        ("A  level+spread, lam=0.5", cfg("base", disc="A", lam=0.5, spread=True)),
        ("A  level+spread, lam=1", cfg("base", disc="A", lam=1.0, spread=True)),
        ("BSIM lam=0.3", cfg("base", disc="BSIM", lam=0.3)),
        ("BSIM lam=0.6", cfg("base", disc="BSIM", lam=0.6)),
        ("BSEQ lam=0.3", cfg("base", disc="BSEQ", lam=0.3)),
        ("BSEQ lam=0.6", cfg("base", disc="BSEQ", lam=0.6)),
        ("BBAYES", cfg("base", disc="BBAYES")),
        ("R1 N", cfg("base", rule="R1")),
        ("R1 BSIM lam=0.6", cfg("base", rule="R1", disc="BSIM", lam=0.6)),
        ("R1 BSEQ lam=0.6", cfg("base", rule="R1", disc="BSEQ", lam=0.6)),
        ("R1 A level lam=1", cfg("base", rule="R1", disc="A", lam=1.0)),
        ("R1 A level+spread lam=1", cfg("base", rule="R1", disc="A", lam=1.0, spread=True)),
    ]
    S["disclosure_full"] = [
        ("full N", cfg("full")),
        ("full A level+spread lam=1", cfg("full", disc="A", lam=1.0, spread=True)),
        ("full BSIM lam=0.6", cfg("full", disc="BSIM", lam=0.6)),
        ("full BSEQ lam=0.6", cfg("full", disc="BSEQ", lam=0.6)),
        ("full BBAYES", cfg("full", disc="BBAYES")),
    ]
    AB = dict(disc="A", lam=0.25)     # regime A as actually used; lam consistent with the persistence trace
    st = dict(eta=3.0, eta_shape="step", eta_len=3)
    S["regimes"] = [
        ("A lam=.25 (actual), base", cfg("base", **AB)),
        ("N, base", cfg("base")),
        ("A lam=1 level+spread, base", cfg("base", disc="A", lam=1.0, spread=True)),
        ("BSIM .6, base", cfg("base", disc="BSIM", lam=0.6)),
        ("BSEQ .6, base", cfg("base", disc="BSEQ", lam=0.6)),
        ("BBAYES, base", cfg("base", disc="BBAYES")),
        ("A lam=.25 (actual), low start 3 for k<=3", cfg("anchor", **AB, **st)),
        ("N, low start 3 for k<=3", cfg("anchor", **st)),
        ("BSEQ .6, low start 3 for k<=3", cfg("anchor", disc="BSEQ", lam=0.6, **st)),
        ("BBAYES, low start 3 for k<=3", cfg("anchor", disc="BBAYES", **st)),
        ("A lam=.25, low start 3 for k<=3, V1", cfg("anchor", rev="V1", **AB, **st)),
        ("A lam=.25, low start 3 for k<=3, VK1", cfg("anchor", rev="VK1", **AB, **st)),
        ("A lam=.25, low start 3 for k<=3, VK2", cfg("anchor", rev="VK2", **AB, **st)),
        ("A lam=.25, low start 3 for k<=3, V2", cfg("anchor", rev="V2", **AB, **st)),
        ("A lam=.25, low start 3 for k<=3, V3", cfg("anchor", rev="V3", **AB, **st)),
    ]
    w2 = dict(theta=0.5, eta=2.0, eta_shape="step", eta_len=3)   # low-start variant not rejected by the traces
    r15 = dict(rule="R1", eta=1.5, eta_shape="step", eta_len=3)
    S["regimes2"] = [
        ("A lam=.25, base (reference)", cfg("base", **AB)),
        ("A lam=.25, R3 theta=.5 + eta=2 k<=3", cfg("anchor", **AB, **w2)),
        ("N, R3 theta=.5 + eta=2 k<=3", cfg("anchor", **w2)),
        ("BSEQ .6, R3 theta=.5 + eta=2 k<=3", cfg("anchor", disc="BSEQ", lam=0.6, **w2)),
        ("BBAYES, R3 theta=.5 + eta=2 k<=3", cfg("anchor", disc="BBAYES", **w2)),
        ("A, w2, V1", cfg("anchor", rev="V1", **AB, **w2)),
        ("A, w2, VK1", cfg("anchor", rev="VK1", **AB, **w2)),
        ("A, w2, VK2", cfg("anchor", rev="VK2", **AB, **w2)),
        ("A, w2, V2 earliest", cfg("anchor", rev="V2", **AB, **w2)),
        ("A, w2, V2 uniform", cfg("anchor", rev="V2U", **AB, **w2)),
        ("A, w2, V3", cfg("anchor", rev="V3", **AB, **w2)),
        ("A lam=.25, R1 + eta=1.5 k<=3", cfg("anchor", **AB, **r15)),
        ("N, R1 + eta=1.5 k<=3", cfg("anchor", **r15)),
        ("BSEQ .6, R1 + eta=1.5 k<=3", cfg("anchor", disc="BSEQ", lam=0.6, **r15)),
        ("BSIM .6, R1 + eta=1.5 k<=3", cfg("anchor", disc="BSIM", lam=0.6, **r15)),
    ]
    S["check285"] = [
        ("R1 absolute (base params)", cfg("base", rule="R1")),
        ("R3 consistent, theta fitted = base", cfg("base")),
        ("R3 strict (theta=0)", cfg("base", theta=0.0)),
        ("R1 + low start (eta=1.5)", cfg("anchor", rule="R1")),
        ("R3 + low start = anchor", cfg("anchor")),
        ("R1 + learning", cfg("learn", rule="R1")),
        ("R3 + learning = learn", cfg("learn")),
        ("full", cfg("full")),
        ("HEAP distance tie", cfg("base", rule="HEAP")),
        ("MID distance tie", cfg("base", rule="MID")),
        ("HEAP block tie (paper rule)", cfg("base", rule="HEAP", tie="block")),
        ("MID block tie", cfg("base", rule="MID", tie="block")),
        ("full V2 earliest", cfg("full", rev="V2")),
        ("full V2 uniform", cfg("full", rev="V2U")),
        ("base V2 earliest", cfg("base", rev="V2")),
        ("base V2 uniform", cfg("base", rev="V2U")),
        ("stepA V0", cfg("anchor", disc="A", lam=0.25, eta=3.0, eta_shape="step", eta_len=3)),
        ("stepA V2 earliest", cfg("anchor", disc="A", lam=0.25, eta=3.0, eta_shape="step", eta_len=3, rev="V2")),
        ("stepA V2 uniform", cfg("anchor", disc="A", lam=0.25, eta=3.0, eta_shape="step", eta_len=3, rev="V2U")),
        ("BSIM hybrid lam=.6", cfg("base", disc="BSIM", lam=0.6)),
        ("BSIM integer lam=.6", cfg("base", disc="BSIMI", lam=0.6)),
        ("R1 BSEQ lam=.6", cfg("base", rule="R1", disc="BSEQ", lam=0.6)),
    ]
    S["revision"] = []
    for base, lab in [("base", "base"), ("full", "full")]:
        for rev in ["V0", "V1", "VK1", "VK2", "V2", "V3"]:
            S["revision"].append((f"{lab} {rev}", cfg(base, rev=rev)))
    for rev in ["V0", "V1", "V3"]:
        S["revision"].append((f"HEAP {rev}", cfg("base", rule="HEAP", rev=rev)))
    S["revision"].append(("full A lam=1 spread V1", cfg("full", disc="A", lam=1.0, spread=True, rev="V1")))
    S["revision"].append(("full BSEQ lam=0.6 V0", cfg("full", disc="BSEQ", lam=0.6)))
    S["revision"].append(("full BSEQ lam=0.6 V1", cfg("full", disc="BSEQ", lam=0.6, rev="V1")))
    return S


def run(suite, N, seed, batch=50000, ref=0):
    confs = suites()[suite]
    t0 = time.time()
    res = []
    for name, p in confs:
        acc = None
        for b0 in range(0, N, batch):
            nb = min(batch, N - b0)
            R = M.draw(nb, p["n"], p["J"], seed + b0)
            o = M.simulate(p, R)
            adv, win, tr = M.outcomes(o["S"], R)
            part = dict(adv=adv, win=win, tr=tr)
            acc = part if acc is None else {k: np.concatenate([acc[k], part[k]]) for k in acc}
        res.append((name, p, acc))
        print(f"  [{name}] done {time.time()-t0:.0f}s", file=sys.stderr)
    print(f"suite {suite}: N = {N} contests per configuration, seed {seed} (batches of {batch}, seed+offset), "
          f"n = {res[0][1]['n']}, J = {res[0][1]['J']}; elapsed {time.time()-t0:.0f}s\n")
    # per-configuration tables
    for name, p, a in res:
        pt = M.position_table(a["adv"], a["win"], a["tr"], ranks=(1, 3, 4))
        sm = M.summary_metrics(a["adv"], a["win"], a["tr"])
        print(f"### {name}")
        print("| | " + " | ".join(f"k={k}" for k in range(1, 11)) + " | D=P(10)-P(1) (SE) |")
        print("|---|" + "---|" * 11)
        for key, lab in [(("adv", 1), "P_1"), (("adv", 3), "P_3"), (("adv", 4), "P_4"), (("win", 1), "W_1"), (("adv", "all"), "Pi")]:
            pr, se = pt[key]
            D = pr[9] - pr[0]; seD = np.hypot(se[9], se[0])
            print(f"| {lab} | " + " | ".join(f"{v:.3f}" for v in pr) + f" | {D:+.3f} ({seD:.3f}) |")
        print(f"overlap with true top 3 = {sm['overlap'].mean():.4f}, exact top 3 = {sm['exact'].mean():.4f}, "
              f"best wins = {sm['bestwin'].mean():.4f}  (max SE {np.sqrt(.25/N):.4f})\n")
    # paired comparisons against the reference configuration
    rn, rp, ra = res[ref]
    print(f"### Paired differences against [{rn}] (same random inputs; SE from per-contest differences)")
    print("| configuration | d overlap | d exact | d best wins | d D_1 | d D_3 | d D_4 | d Pi(1) |")
    print("|---|---|---|---|---|---|---|---|")

    def contrib(a, r, key="adv"):
        X = a[key] if key == "adv" else a["win"]
        m = a["tr"] == r
        c10 = (X[:, 9] & m[:, 9]) / m[:, 9].sum()
        c1 = (X[:, 0] & m[:, 0]) / m[:, 0].sum()
        return c10 - c1
    rs = M.summary_metrics(ra["adv"], ra["win"], ra["tr"])
    for name, p, a in res:
        if name == rn:
            continue
        sm = M.summary_metrics(a["adv"], a["win"], a["tr"])
        cells = []
        for k in ["overlap", "exact", "bestwin"]:
            d = sm[k] - rs[k]
            cells.append(f"{d.mean():+.4f} ({d.std()/np.sqrt(N):.4f})")
        for r in (1, 3, 4):
            d = contrib(a, r) - contrib(ra, r)
            cells.append(f"{d.sum():+.4f} ({d.std()*np.sqrt(N):.4f})")
        d = a["adv"][:, 0].astype(float) - ra["adv"][:, 0]
        cells.append(f"{d.mean():+.4f} ({d.std()/np.sqrt(N):.4f})")
        print(f"| {name} | " + " | ".join(cells) + " |")
    print(f"\nelapsed {time.time()-t0:.0f}s")


if __name__ == "__main__":
    suite = sys.argv[1]
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 400000
    seed = int(sys.argv[3]) if len(sys.argv) > 3 else 20261219
    run(suite, N, seed)
