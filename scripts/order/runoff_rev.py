"""Section 12.15: the revisions of Section 12.6 (V1, VK1, VK2: every judge revises every score, then the
total decides) on the same draws as runoff.py, for comparison with the vote on the last place.
usage: python3 runoff_rev.py [N] [seed]   (same seed and batches as runoff.py)
"""
import sys, json, time
import numpy as np
import m1order as M
from runoff import MECH, A0, load, metrics, select

N = int(sys.argv[1]) if len(sys.argv) > 1 else 100000
SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 2851501
BATCH = min(25000, N)

if __name__ == "__main__":
    t0 = time.time()
    out = {}
    print(f"| J | regime | mechanism | revision | exact top 3 | P(true 3rd adv.) | loss | D_adv |")
    print("|---|---|---|---|---|---|---|---|")
    for J in (7, 9):
        for reg in ("N", "A"):
            for lab, base, kw in MECH:
                for rev in ("V0", "V1", "VK1", "VK2"):
                    p = load(base); p.update(kw); p["J"] = J; p["rev"] = rev
                    if reg == "A": p.update(A0)
                    acc = {}
                    for b in range(N // BATCH):
                        R = M.draw(BATCH, 10, J, SEED + 1000 * b)
                        o = M.simulate(p, R)
                        adv, _ = select(o["S"], o["X"], R, None, None)
                        for k, (x, n) in metrics(adv, R).items():
                            x0, n0 = acc.get(k, (0.0, 0)); acc[k] = (x0 + float(x), n0 + int(n))
                    v = {k: x / n for k, (x, n) in acc.items()}
                    v["dadv"] = (v["P3_9"] - v["P3_0"] + v["P4_9"] - v["P4_0"]) / 2
                    out[f"J={J} | {reg} | {lab} | {rev}"] = v
                    print(f"| {J} | {reg} | {lab} | {rev} | {v['exact']:.4f} | {v['p3']:.4f} | {v['loss']:.4f} | {v['dadv']:+.4f} |", flush=True)
    json.dump(out, open("out_runoff_rev.json", "w"))
    print(f"\nN = {N} per row, seed {SEED} (batches of {BATCH}, seeds seed + 1000 b, as runoff.py); elapsed {time.time()-t0:.0f}s")
