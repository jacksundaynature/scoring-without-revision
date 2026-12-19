"""Spread of the MAP fits for prior SD 1, 2 (used) and 4.  Usage: python3 -I rank/prior_sensitivity.py data rank/out
Output: rank/out/a_prior_sensitivity.csv (per year: PL log-worth SD and Thurstone mu SD for each prior SD)."""
import csv
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run_a as A  # noqa: E402
import models as M  # noqa: E402
import numpy as np  # noqa: E402


def main():
    d, o = sys.argv[1], sys.argv[2]
    S = A.load(d)
    rows = []
    for y in sorted(S):
        prof, _ = A.contest_profiles(S, y)
        n = len(prof[0])
        row = dict(year=y, separated=int(bool(M.separating_sets(prof, n))))
        for sd in (1.0, 2.0, 4.0):
            pl = M.fit_pl_map(prof, n, sd)
            P = np.array(prof, float)
            z0 = (P - P.mean(1, keepdims=True)) / P.std(1, keepdims=True)
            th = M.fit_thurstone_map(prof, n, [z0.mean(0), pl["lw"] * 0.6], sd)
            row[f"pl_sd_prior{sd:g}"] = f"{pl['lw'].std():.4f}"
            row[f"th_sd_prior{sd:g}"] = f"{th['mu'].std():.4f}"
        rows.append(row)
    with open(os.path.join(o, "a_prior_sensitivity.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    import statistics
    for sep in (1, 0):
        L = [r for r in rows if r["separated"] == sep]
        print("separated" if sep else "not separated", len(L),
              {k: f"{statistics.median(float(r[k]) for r in L):.3f}" for k in ("th_sd_prior1", "th_sd_prior2", "th_sd_prior4")})


if __name__ == "__main__":
    main()
