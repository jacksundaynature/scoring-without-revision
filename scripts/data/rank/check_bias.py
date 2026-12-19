"""Check: does refitting on data simulated from the fitted model inflate the spread of the fitted values?
(plug-in simulation then overstates agreement).  Usage: python3 -I rank/check_bias.py data rank/out [R]"""
import collections, csv, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import models as M  # noqa: E402
import numpy as np  # noqa: E402
from run_a import load, impose, stats  # noqa: E402

def main():
    d, o = sys.argv[1], sys.argv[2]
    R = int(sys.argv[3]) if len(sys.argv) > 3 else 20
    S = load(d)
    rng = np.random.default_rng(7)
    rows = []
    for y in (2002, 2008, 2015, 2020, 2024):
        judges = list(S[y]); acts = list(S[y][judges[0]])
        tot = {a: sum(S[y][j][a] for j in judges) for a in acts}
        acts.sort(key=lambda a: -tot[a])
        n, J = len(acts), len(judges)
        prof = [[S[y][j][a] for a in acts] for j in judges]
        patterns = []
        for sc in prof:
            pat = []
            for k, Bk in enumerate(M.blocks_of(sc)):
                pat += [-k] * len(Bk)
            patterns.append(np.array(pat, float))
        pl = M.fit_pl(prof, n)
        th = M.fit_thurstone(prof, n, pl["lw"] * 0.6)
        ml = M.fit_mallows(prof, n)
        for name, samp, true in (("thurstone", lambda: M.sample_thurstone(th["mu"], rng, J), th["mu"].std()),
                                 ("pl", lambda: M.sample_pl(pl["lw"], rng, J), pl["lw"].std()),
                                 ("mallows", lambda: M.sample_mallows(ml["order"], ml["theta"], rng, J), ml["theta"])):
            est, taus = [], []
            for r in range(R):
                P = impose(samp(), patterns)
                pr = [list(P[j]) for j in range(J)]
                if name == "thurstone":
                    f = M.fit_thurstone(pr, n, th["mu"]); est.append(f["mu"].std())
                elif name == "pl":
                    f = M.fit_pl(pr, n); est.append(f["lw"].std())
                else:
                    f = M.fit_mallows(pr, n); est.append(f["theta"])
            rows.append(dict(year=y, model=name, fitted=f"{true:.4f}", refit_mean=f"{np.mean(est):.4f}", refit_sd=f"{np.std(est):.4f}", R=R))
            print(rows[-1], file=sys.stderr)
    with open(os.path.join(o, "a_bias_check.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

if __name__ == "__main__":
    main()
