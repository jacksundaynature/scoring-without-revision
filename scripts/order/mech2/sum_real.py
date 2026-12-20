"""Table for (1): oracle grid (sim/ and the budget grid K2 here) against information-limited policies (N, A).
Differences realistic - oracle use independent contests: SE = sqrt(SE_r^2 + SE_o^2).
Usage: python3 sum_real.py  -> out/table_real.md"""
import csv, os
import numpy as np

SIM = os.path.join("out", "sim1")   # copies of the sim/ outputs used here


def load(fn, keycol="format"):
    if not os.path.exists(fn):
        return {}
    return {(r["gamma"], r[keycol]): r for r in csv.DictReader(open(fn))}


lines = []
for tgt, oseed in (("t4", 6120101), ("rand", 6120201)):
    for K in (None, 2):
        if K is None:
            orc = load(os.path.join(SIM, f"inc_{tgt}_D3_tau0_review.csv")); oname = "oracle grid (sim/, 82 strategies)"
        else:
            orc = load(os.path.join("out", f"inc_K2_{tgt}_D3_tau0_review_s{oseed}.csv")); oname = "oracle budget grid (58 strategies)"
        rN = load(os.path.join("out", f"real_{tgt}_N{'' if K is None else '_K2'}.csv"))
        rA = load(os.path.join("out", f"real_{tgt}_A{'' if K is None else '_K2'}.csv"))
        if not (orc and rN and rA):
            continue
        lines += ["", f"**target {tgt}, {'no budget' if K is None else 'budget K = 2'}**; oracle = {oname}", "",
                  "| gamma | format | oracle gain ± SE | (N) gain ± SE | (A) gain ± SE | (N) − oracle ± SE | (A) − (N) ± SE | oracle trigger part | (N) trigger part | (A) trigger part | (N) policy | (A) policy |",
                  "|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for key in rN:
            if "-" in key[0]:
                continue
            o, n_, a = orc.get(key), rN[key], rA[key]
            if o is None:
                continue
            f = lambda r, k: float(r[k])
            dno = f(n_, "gain") - f(o, "gain"); sdno = np.hypot(f(n_, "se_gain"), f(o, "se_gain"))
            dan = f(a, "gain") - f(n_, "gain"); sdan = np.hypot(f(a, "se_gain"), f(n_, "se_gain"))
            lines.append(f"| {key[0]} | {key[1]} | {o['gain']} ± {o['se_gain']} | {n_['gain']} ± {n_['se_gain']} | "
                         f"{a['gain']} ± {a['se_gain']} | {dno:.4f} ± {sdno:.4f} | {dan:.4f} ± {sdan:.4f} | "
                         f"{o['trigger_part']} ± {o['se_trigger_part']} | {n_['trigger_part']} ± {n_['se_trigger_part']} | "
                         f"{a['trigger_part']} ± {a['se_trigger_part']} | {n_['policy']} | {a['policy']} |")
open(os.path.join("out", "table_real.md"), "w").write("\n".join(lines).strip() + "\n")
print("\n".join(lines))
