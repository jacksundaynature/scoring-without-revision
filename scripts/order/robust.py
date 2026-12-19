"""Robustness of the main conclusions to the calibrated values.

For each parameter variation and each configuration: Pi(1) - 0.3, the order-effect indices
  D_adv = (D_3 + D_4)/2  (a late act's advantage at the top-3 cut; D_r = P_r(10) - P_r(1))
  D_acc = (D_3 - D_4)/2  (how much better a late act is classified at the cut)
and the exact-top-3 rate minus that of 'base N' on the same random inputs (paired).
usage: python3 robust.py [N] [seed]
"""
import sys, json, time
import numpy as np
import m1order as M

N = int(sys.argv[1]) if len(sys.argv) > 1 else 200000
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 99


def load(name):
    p = dict(M.DEFAULT); p.update(json.load(open(f"calib_{name}.json"))); return p


CONFS = [("base N", "base", {}), ("anchor N", "anchor", {}), ("full N", "full", {}),
         ("HEAP-b", "base", dict(rule="HEAP", tie="block")),
         ("BSIM .6", "base", dict(disc="BSIM", lam=0.6)), ("BSEQ .6", "base", dict(disc="BSEQ", lam=0.6)),
         ("affine inv.", "base", dict(disc="BBAYES")), ("A lev+spr 1", "base", dict(disc="A", lam=1.0, spread=True)),
         ("full V1", "full", dict(rev="V1")), ("full VK1", "full", dict(rev="VK1")),
         ("full V2-e", "full", dict(rev="V2")), ("full V2-u", "full", dict(rev="V2U")), ("full V3", "full", dict(rev="V3"))]

VARS = [("calibrated", {}), ("sigma x0.7", dict(sigma_mult=0.7)), ("sigma x1.3", dict(sigma_mult=1.3)),
        ("tau=0.5", dict(tau=0.5)), ("J=9", dict(J=9)), ("theta=0", dict(theta=0.0)),
        ("kappa x0.8", dict(kappa_mult=0.8)), ("kappa x1.2", dict(kappa_mult=1.2)),
        ("mu+1.5 (less headroom)", dict(mu_add=1.5)), ("eta=0.75", dict(eta_anchor=0.75)),
        ("eta=3", dict(eta_anchor=3.0)), ("lam0=1, delta=1", dict(lam0=1.0, delta_learn=1.0))]


def apply(p, v):
    p = dict(p)
    for k, val in v.items():
        if k == "sigma_mult": p["sigma"] *= val
        elif k == "kappa_mult": p["kappa"] *= val
        elif k == "mu_add": p["mu"] += val
        elif k == "eta_anchor":
            if p["eta"] > 0: p["eta"] = val
        elif k == "delta_learn":
            if p["learn"]: p["delta"] = val
        elif k == "lam0":
            p["lam0"] = val
        elif k == "theta":
            if p["rule"] == "R3": p["theta"] = val
        else: p[k] = val
    return p


t0 = time.time()
print(f"N = {N} contests per cell, seed {seed} (batches of 100000 with seed+offset); paired within a variation\n")
summary = {}
for vlab, v in VARS:
    print(f"### {vlab}")
    print("| configuration | Pi(1)-0.3 | D_adv | D_acc | exact top 3 | d exact vs base N |")
    print("|---|---|---|---|---|---|")
    ref = None
    for clab, base, kw in CONFS:
        p = load(base); p.update(kw); p = apply(p, v)
        acc = None
        for b0 in range(0, N, 100000):
            R = M.draw(min(100000, N - b0), p["n"], p["J"], seed + b0)
            o = M.simulate(p, R); adv, win, tr = M.outcomes(o["S"], R)
            part = (adv, win, tr); acc = part if acc is None else tuple(np.concatenate([a, b]) for a, b in zip(acc, part))
        pt = M.position_table(*acc, ranks=(3, 4))
        d3 = pt[("adv", 3)][0][9] - pt[("adv", 3)][0][0]; d4 = pt[("adv", 4)][0][9] - pt[("adv", 4)][0][0]
        se = np.hypot(np.hypot(pt[("adv", 3)][1][9], pt[("adv", 3)][1][0]), np.hypot(pt[("adv", 4)][1][9], pt[("adv", 4)][1][0])) / 2
        ex = M.summary_metrics(*acc)["exact"]
        if ref is None: ref = ex
        d = ex - ref
        pi1 = pt[("adv", "all")][0][0] - 0.3
        summary[(vlab, clab)] = (pi1, (d3 + d4) / 2, (d3 - d4) / 2, ex.mean(), d.mean())
        print(f"| {clab} | {pi1:+.3f} | {(d3+d4)/2:+.3f} | {(d3-d4)/2:+.3f} | {ex.mean():.3f} | {d.mean():+.4f} ({d.std()/np.sqrt(N):.4f}) |")
    print(f"(SE of D_adv and D_acc about {se:.3f}; SE of Pi(1) about {np.sqrt(.21/N*10):.3f})\n", flush=True)

print("### Compact view: D_adv by variation (rows) and configuration (columns)")
print("| variation | " + " | ".join(c for c, _, _ in CONFS) + " |")
print("|---|" + "---|" * len(CONFS))
for vlab, _ in VARS:
    print(f"| {vlab} | " + " | ".join(f"{summary[(vlab, c)][1]:+.3f}" for c, _, _ in CONFS) + " |")
print("\n### Compact view: d exact top 3 vs base N")
print("| variation | " + " | ".join(c for c, _, _ in CONFS[1:]) + " |")
print("|---|" + "---|" * (len(CONFS) - 1))
for vlab, _ in VARS:
    print(f"| {vlab} | " + " | ".join(f"{summary[(vlab, c)][4]:+.3f}" for c, _, _ in CONFS[1:]) + " |")
print(f"\nelapsed {time.time()-t0:.0f}s")
