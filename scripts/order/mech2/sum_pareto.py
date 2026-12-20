"""Tables for (2) and (4).
(2) out/table_coal.md: coalitions and opposing judges (from out/coal_t4.csv, out/coal_rand.csv).
(4) out/table_pareto.md: for each gamma, the variants on the Pareto front of (err, F_cv, gain) (all three to be
    small; point estimates), and the variants whose three point estimates are all below those of F1, with the
    number of them for which all three differences exceed 2 combined SE (independent runs per measure: err and gain
    use different contests from F, and each variant's err is compared with F1's on the same contests, so the
    combined SE sqrt(SE1^2 + SE2^2) is conservative for err and gain).
Usage: python3 sum_pareto.py"""
import csv, os
import numpy as np

out = []
for tgt in ("t4", "rand"):
    fn = os.path.join("out", f"coal_{tgt}.csv")
    if not os.path.exists(fn):
        continue
    R = list(csv.DictReader(open(fn)))
    out += ["", f"**target {tgt}** (change from honest scoring ± SE, paired)", "",
            "| gamma | format | k1 Δ P(T) | k2 Δ P(T) | k3 Δ P(T) | opp Δ P(T) | neg Δ P(T) | oppT Δ P(T) | negT Δ P(T) | interaction oppT−k1−negT | k1 Δ err | k2 Δ err | k3 Δ err | oppT Δ err | k3 Δ P(best) |",
            "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    keys = sorted({(r["gamma"], r["format"]) for r in R}, key=lambda k: (float(k[0]), k[1]))
    d = {(r["gamma"], r["format"], r["scenario"]): r for r in R}
    for g, f in keys:
        x = lambda sc, a, b: f"{d[(g, f, sc)][a]} ± {d[(g, f, sc)][b]}"
        out.append(f"| {g} | {f} | {x('k1', 'd_p_T', 'se_d_p_T')} | {x('k2', 'd_p_T', 'se_d_p_T')} | {x('k3', 'd_p_T', 'se_d_p_T')} | "
                   f"{x('opp', 'd_p_T', 'se_d_p_T')} | {x('neg', 'd_p_T', 'se_d_p_T')} | {x('oppT', 'd_p_T', 'se_d_p_T')} | {x('negT', 'd_p_T', 'se_d_p_T')} | {x('oppT-k1-negT (interaction)', 'd_p_T', 'se_d_p_T')} | "
                   f"{x('k1', 'd_wrong', 'se_d_wrong')} | {x('k2', 'd_wrong', 'se_d_wrong')} | {x('k3', 'd_wrong', 'se_d_wrong')} | "
                   f"{x('oppT', 'd_wrong', 'se_d_wrong')} | {x('k3', 'd_best', 'se_d_best')} |")
    hon = [f"{d[(g, f, 'honest')]['wrong_top3']}" for g, f in keys]
if out:
    open(os.path.join("out", "table_coal.md"), "w").write("\n".join(out).strip() + "\n")
    print("\n".join(out))

fn = os.path.join("out", "pareto.csv")
if os.path.exists(fn):
    R = list(csv.DictReader(open(fn)))
    lines = []
    for g in sorted({r["gamma"] for r in R}, key=float):
        rows = [r for r in R if r["gamma"] == g]
        v = np.array([[float(r["err"]), float(r["F_cv"]), float(r["gain"])] for r in rows])
        s = np.array([[float(r["se_err"]), float(r["se_F"]), float(r["se_gain"])] for r in rows])
        front = [i for i in range(len(rows)) if not any((v[j] <= v[i]).all() and (v[j] < v[i]).any() for j in range(len(rows)))]
        i1 = [r["format"] for r in rows].index("F1")
        below = [i for i in range(len(rows)) if (v[i] < v[i1]).all()]
        sig = [i for i in below if ((v[i1] - v[i]) > 2 * np.hypot(s[i], s[i1])).all()]
        lines += ["", f"**gamma = {g}**: {len(rows)} variants, {len(front)} on the Pareto front; "
                  f"{len(below)} with all three point estimates below F1, {len(sig)} of them by more than 2 combined SE in all three", "",
                  "| variant | err ± SE | F (cv) ± SE | gain ± SE | trigger rate | scorings | front | all three below F1 |",
                  "|---|---|---|---|---|---|---|---|"]
        for i in sorted(set(front) | {i1} | set(below), key=lambda i: v[i][0]):
            r = rows[i]
            lines.append(f"| {r['format']} | {r['err']} ± {r['se_err']} | {r['F_cv']} ± {r['se_F']} | {r['gain']} ± {r['se_gain']} | "
                         f"{r['trigger']} | {r['scorings']} | {'yes' if i in front else ''} | {'yes' if i in below else ''}{' (2 SE)' if i in sig else ''} |")
    open(os.path.join("out", "table_pareto.md"), "w").write("\n".join(lines).strip() + "\n")
    print("\n".join(lines))
