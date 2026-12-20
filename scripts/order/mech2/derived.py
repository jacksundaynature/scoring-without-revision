"""Derived checks quoted in section_sim2.md -> out/derived.txt
  (a) largest standardised excess of the (N) policy's gain over the oracle grid's (SIM2.1, both targets, no budget
      and K = 2): (N - oracle) / sqrt(SE_N^2 + SE_o^2);
  (b) smallest (gain_variant - gain_F1) / (SE_variant + SE_F1) over all variants and gamma (SIM2.4)."""
import csv, os
import numpy as np
z = -9
for t, os_ in (("t4", 6120101), ("rand", 6120201)):
    for K in ("", "_K2"):
        of = os.path.join("out", "sim1", f"inc_{t}_D3_tau0_review.csv") if not K else os.path.join("out", f"inc_K2_{t}_D3_tau0_review_s{os_}.csv")
        o = {(r["gamma"], r["format"]): r for r in csv.DictReader(open(of))}
        n = {(r["gamma"], r["format"]): r for r in csv.DictReader(open(os.path.join("out", f"real_{t}_N{K}.csv")))}
        for k in n:
            if "-" in k[0] or k not in o:
                continue
            z = max(z, (float(n[k]["gain"]) - float(o[k]["gain"])) / np.hypot(float(n[k]["se_gain"]), float(o[k]["se_gain"])))
R = list(csv.DictReader(open(os.path.join("out", "pareto.csv"))))
m = 9e9
for g in ("0.0", "0.25", "0.5"):
    rows = [r for r in R if r["gamma"] == g]; f = [r for r in rows if r["format"] == "F1"][0]
    m = min(m, min((float(r["gain"]) - float(f["gain"])) / (float(r["se_gain"]) + float(f["se_gain"])) for r in rows if r is not f))
txt = f"(a) largest standardised excess of (N) over oracle: {z:.2f}\n(b) smallest gain separation from F1 in sums of SE: {m:.2f}\n"
open(os.path.join("out", "derived.txt"), "w").write(txt); print(txt)
