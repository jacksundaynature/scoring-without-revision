"""Confirmation analysis (ANS-301): pool the per-contest values of the confirmation runs (disjoint seeds, see
check_seeds.py and notes.md) and estimate, per contest and then over contests:
  d_gain(g)  = gain(g) - gain(0)                         (gain of the oracle-grid strategy, SIM.2)
  d_trig(g)  = trig(g) - trig(0),  trig = free - blind    (trigger part)
for the normalised contrast in both stages (primary family: 10 changes, Bonferroni 2.81 SE), the contrast as in
§12.12 (raw), and the normalised contrast in one stage only (first round / re-review); and the paired stage
contrast  d_trig[re-review only] - d_trig[first round only]  on the same contests and inner draws.
SE = sample SD of the per-contest values / sqrt(number of contests).  Usage: python3 pool_conf.py -> out/table_conf.md"""
import os, glob
import numpy as np

CONF = [20000101 + 1000000 * k for k in range(8)]
FMT = ["F2", "F3(h=2)", "F4(h=2,b=1)", "F4(h=2,b=4)", "F5"]
FN = {"F2": "F2", "F3(h=2)": "F3", "F4(h=2,b=1)": "F4, $b=1$", "F4(h=2,b=4)": "F4, $b=4$", "F5": "F5"}
VARS = {"normalised, both stages": "_norm", "as §12.12, both stages": "", "normalised, first round only": "_norm_ctxfirst",
        "normalised, re-review only": "_norm_ctxrr"}


def load(suffix):
    out, used = {}, []
    for s in CONF:
        fn = os.path.join("out", f"inc_t4_D3_tau0_review{suffix}_s{s}_pc.npz")
        if not os.path.exists(fn):
            continue
        z = np.load(fn); used.append(s)
        for k in z.files:
            out.setdefault(k, []).append(z[k])
    return {k: np.concatenate(v) for k, v in out.items()}, used


def per_contest(D, fmt, g, kind):
    f = lambda gg: D[f"{gg}|{fmt}|free"] - (D[f"{gg}|{fmt}|blind"] if kind == "trig" else 0)
    return f(g) - f(0.0)


est = lambda x: (x.mean(), x.std(ddof=1) / np.sqrt(len(x)))
lines = ["| contrast and stage | format | runs (contests) | Δ gain, $\\gamma=0.25$ | Δ gain, $\\gamma=0.5$ | Δ trigger part, $\\gamma=0.25$ [95% interval] (z) | Δ trigger part, $\\gamma=0.5$ [95% interval] (z) |",
         "|---|---|---|---|---|---|---|"]
data = {}
for name, suf in VARS.items():
    D, used = load(suf)
    if not used:
        continue
    data[name] = (D, used)
    for fmt in FMT:
        c = []
        for kind in ("gain", "trig"):
            for g in (0.25, 0.5):
                m, s = est(per_contest(D, fmt, g, kind))
                c.append(f"{m:.4f} ± {s:.4f}" + (f" [{m - 1.96 * s:.4f}, {m + 1.96 * s:.4f}] ({m / s:.2f})" if kind == "trig" else ""))
        lines.append(f"| {name} | {FN[fmt]} | {len(used)} ({4000 * len(used):,}) | " + " | ".join(c) + " |")
# paired stage contrast
a, b = "normalised, re-review only", "normalised, first round only"
if a in data and b in data:
    common = sorted(set(data[a][1]) & set(data[b][1]))
    lines += ["", "**Paired stage contrast** (Δ trigger part with the contrast in re-review only minus that with the contrast in the first round only; same contests and inner draws)", "",
              "| format | runs (contests) | $\\gamma=0.25$ [95% interval] (z) | $\\gamma=0.5$ [95% interval] (z) |", "|---|---|---|---|"]
    if common == data[a][1] == data[b][1]:
        for fmt in FMT:
            c = []
            for g in (0.25, 0.5):
                m, s = est(per_contest(data[a][0], fmt, g, "trig") - per_contest(data[b][0], fmt, g, "trig"))
                c.append(f"{m:.4f} ± {s:.4f} [{m - 1.96 * s:.4f}, {m + 1.96 * s:.4f}] ({m / s:.2f})")
            lines.append(f"| {FN[fmt]} | {len(common)} ({4000 * len(common):,}) | " + " | ".join(c) + " |")
open(os.path.join("out", "table_conf.md"), "w").write("\n".join(lines) + "\n")
print("\n".join(lines))
