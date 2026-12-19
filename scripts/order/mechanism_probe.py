"""Probe of the sign of the order effect under rule R3 (theta = 0): which ingredient makes early or
late positions favoured?  Varies J, perception noise sigma, the scale (headroom) and judge levels.
usage: python3 mechanism_probe.py [N] [seed]"""
import sys, json, time
import numpy as np, m1order as M
N = int(sys.argv[1]) if len(sys.argv) > 1 else 400000
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 7
base = dict(M.DEFAULT); base.update(json.load(open("calib_base.json"))); base["theta"] = 0.0
rows = [("J=7 calibrated (sigma=.83, beta, omega, zeta)", {}),
        ("J=7 sigma=0", dict(sigma=0.0)),
        ("J=7 sigma=0, beta=omega=zeta=0", dict(sigma=0.0, beta=0.0, omega=0.0, zeta_sd=0.0)),
        ("J=7 beta=omega=zeta=0", dict(beta=0.0, omega=0.0, zeta_sd=0.0)),
        ("J=7 scale 0..200 (no cap)", dict(Lo=0, Hi=200)),
        ("J=7 sigma=0, scale 0..200", dict(sigma=0.0, Lo=0, Hi=200)),
        ("J=7 mu=96 (little headroom)", dict(mu=96.0)),
        ("J=7 sigma=0, mu=96", dict(sigma=0.0, mu=96.0)),
        ("J=7 kappa x2 (coarser ties rarer)", dict(kappa=5.3)),
        ("J=7 kappa /2 (more ties)", dict(kappa=1.33)),
        ("J=1 calibrated", dict(J=1)),
        ("J=1 sigma=0", dict(J=1, sigma=0.0)),
        ("J=1 sigma=0, scale 0..200", dict(J=1, sigma=0.0, Lo=0, Hi=200))]
print(f"N={N} contests per row, seed {seed}; rule R3 theta=0 vs R1 on the same inputs (paired)")
print("| setting | R1 D_3 | R3 D_3 | R3 D_4 | R3 D_1(win) | R3 Pi(1) | R3 Pi(10) |")
print("|---|---|---|---|---|---|---|")
t0 = time.time()
for lab, kw in rows:
    out = {}
    for rule in ("R1", "R3"):
        p = dict(base); p.update(kw); p["rule"] = rule
        acc = None
        for b0 in range(0, N, 100000):
            R = M.draw(min(100000, N - b0), p["n"], p["J"], seed + b0)
            o = M.simulate(p, R); adv, win, tr = M.outcomes(o["S"], R)
            part = (adv, win, tr); acc = part if acc is None else tuple(np.concatenate([a, b]) for a, b in zip(acc, part))
        out[rule] = M.position_table(*acc, ranks=(1, 3, 4))
    f = lambda pt, key: pt[key][0][9] - pt[key][0][0]
    se = lambda pt, key: np.hypot(pt[key][1][9], pt[key][1][0])
    a, b = out["R1"], out["R3"]
    print(f"| {lab} | {f(a,('adv',3)):+.3f} | {f(b,('adv',3)):+.3f} ({se(b,('adv',3)):.3f}) | {f(b,('adv',4)):+.3f} | {f(b,('win',1)):+.3f} | {b[('adv','all')][0][0]:.3f} | {b[('adv','all')][0][9]:.3f} |")
print(f"elapsed {time.time()-t0:.0f}s")
