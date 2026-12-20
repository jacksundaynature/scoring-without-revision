"""[WITHDRAWN, kept for the record; ANS-301] The runs pooled here share batches (seeds s + 1000 b with runs 10,000
apart), so the independence assumed below is false and the SEs are too small.  See pool_conf.py for the
confirmation analysis on disjoint seeds.
Table for (3): paired changes of the gain and of the trigger part from gamma = 0, pooled over independent seeds.
Each seed is a separate run of 4,000 contests (run_inc.py, D = 3, true 4th); the pooled estimate is the mean of the
per-seed estimates and its SE is sqrt(sum SE_s^2) / (number of seeds).  Approximate 95% interval: +-1.96 SE.
Variants: contrast as in AMR-2026-007 §12.12 ("raw") or normalised ("norm"); contrast in both rounds ("both"),
only in the first round ("first") or only in re-review ("rr").
Usage: python3 sum_power.py -> out/table_power.md"""
import csv, os, glob
import numpy as np

SIM = os.path.join("..", "sim", "out")
VAR = {
    ("raw", "both"): [os.path.join(SIM, "inc_t4_D3_tau0_review.csv")] + sorted(glob.glob("out/inc_t4_D3_tau0_review_s6[12][0-9]0101.csv")),
    ("norm", "both"): [os.path.join(SIM, "inc_t4_D3_tau0_review_norm.csv")] + sorted(glob.glob("out/inc_t4_D3_tau0_review_norm_s6[12][0-9]0101.csv")),
    ("norm", "first"): sorted(glob.glob("out/inc_t4_D3_tau0_review_norm_ctxfirst_s*.csv")),
    ("norm", "rr"): sorted(glob.glob("out/inc_t4_D3_tau0_review_norm_ctxrr_s*.csv")),
}
lines = ["| contrast | context | format | seeds (contests) | Δ gain, γ=0.25 | Δ gain, γ=0.5 | Δ trigger part, γ=0.25 [95% interval] | Δ trigger part, γ=0.5 [95% interval] |",
         "|---|---|---|---|---|---|---|---|"]
for (cv, ctx), files in VAR.items():
    if not files:
        continue
    data = {}
    for fn in files:
        for r in csv.DictReader(open(fn)):
            if "-" not in r["gamma"]:
                continue
            k = (r["format"], r["gamma"], "trig" if r["trigger_part"] else "gain")
            v = (float(r["trigger_part"] or r["gain"]), float(r["se_trigger_part"] or r["se_gain"]))
            data.setdefault(k, []).append(v)
    for fmt in ("F2", "F3(h=2)", "F4(h=2,b=1)", "F4(h=2,b=4)", "F5"):
        cells = []
        for kind in ("gain", "trig"):
            for g in ("0.25-0", "0.5-0"):
                L = data[(fmt, g, kind)]
                m = np.mean([x for x, _ in L]); s = np.sqrt(sum(e * e for _, e in L)) / len(L)
                cells.append(f"{m:.4f} ± {s:.4f}" + (f" [{m - 1.96 * s:.4f}, {m + 1.96 * s:.4f}]" if kind == "trig" else ""))
        lines.append(f"| {cv} | {ctx} | {fmt} | {len(files)} ({4000 * len(files):,}) | " + " | ".join(cells) + " |")
open(os.path.join("out", "v1", "table_power_overlapping.md"), "w").write("\n".join(lines) + "\n")
print("\n".join(lines))
for k, f in VAR.items():
    print(k, f)
