"""Tables for section_sim.md from out/*.csv.  Usage: python3 summarize.py [suffix]   (suffix e.g. _norm)"""
import csv, os, sys

SUF = sys.argv[1] if len(sys.argv) > 1 else ""
O = "out"


def rd(fn):
    p = os.path.join(O, fn)
    return list(csv.DictReader(open(p))) if os.path.exists(p) else None


af = (rd(f"af_tau0_review{SUF}.csv") or []) + (rd(f"af_F6_tau0_review{SUF}.csv") or [])
inc = {t: (rd(f"inc_{t}_D3_tau0_review{SUF}.csv") or []) + (rd(f"inc_F6_{t}_D3_tau0_review{SUF}.csv") or [])
       for t in ("t4", "rand")}
fmts = ["F1", "F2", "F3(h=2)", "F4(h=2,b=1)", "F4(h=2,b=4)", "F5",
        "F6(delta=1)", "F6(delta=100)", "F6(delta=1e+06)", "F6(delta=inf)"]
out = [f"# Main table (tau = 0{', normalised contrast' if SUF else ''})", ""]
out.append("| gamma | format | scorings | P(top 3 wrong) | P(best advances) | F (cv) ± SE | worst act, positions "
           "| I: true 4th, gain ± SE | trigger part ± SE | I: random act, gain ± SE | trigger part ± SE |")
out.append("|" + "---|" * 11)
for g in ("0.0", "0.25", "0.5"):
    for f in fmts:
        a = next((r for r in af if r["gamma"] == g and r["format"] == f), None) if af else None
        cells = [g, f]
        cells += [a["scorings"], a["wrong_top3"], a["best_adv"], f"{a['F_cv']} ± {a['se_F_cv']}",
                  f"{a['F_act']}, {a['F_pos']}"] if a else ["—"] * 5
        for t in ("t4", "rand"):
            r = next((r for r in inc[t] if r["gamma"] == g and r["format"] == f), None) if inc[t] else None
            cells += [f"{r['gain']} ± {r['se_gain']}", f"{r['trigger_part']} ± {r['se_trigger_part']}"] if r else ["—"] * 2
        out.append("| " + " | ".join(cells) + " |")
out += ["", "## Paired differences from gamma = 0 (same contests and draws)", "",
        "| format | target | gamma | Δ gain ± SE | Δ trigger part ± SE |", "|---|---|---|---|---|"]
for t in ("t4", "rand"):
    if not inc[t]:
        continue
    for f in fmts:
        for g in ("0.25-0", "0.5-0"):
            rs = [r for r in inc[t] if r["gamma"] == g and r["format"] == f]
            if not rs:
                continue
            dg = next(r for r in rs if r["gain"]); dt = next(r for r in rs if r["trigger_part"])
            out.append(f"| {f} | {t} | {g} | {dg['gain']} ± {dg['se_gain']} | {dt['trigger_part']} ± {dt['se_trigger_part']} |")
if not SUF:
    out += ["", "## tau = 0.5 (illustrative, outside the calibration): review vs reperform, target true 4th, D = 3", "",
            "| gamma | format | mode | P(top 3 wrong) | F (cv) ± SE | gain ± SE | trigger part ± SE |", "|---|---|---|---|---|---|---|"]
    for g in ("0.0", "0.25", "0.5"):
        for f in fmts[:6]:
            for m in ("review", "reperform"):
                a = next((r for r in (rd(f"af_tau0.5_{m}.csv") or []) if r["gamma"] == g and r["format"] == f), None)
                r = next((r for r in (rd(f"inc_t4_D3_tau0.5_{m}.csv") or []) if r["gamma"] == g and r["format"] == f), None)
                if a is None and r is None:
                    continue
                out.append(f"| {g} | {f} | {m} | " + (f"{a['wrong_top3']} | {a['F_cv']} ± {a['se_F_cv']} | " if a else "— | — | ")
                           + (f"{r['gain']} ± {r['se_gain']} | {r['trigger_part']} ± {r['se_trigger_part']} |" if r else "— | — |"))
if not SUF and rd("inc_t4_D1_tau0_review.csv"):
    out += ["", "## Per-score bound D = 1 (target true 4th, tau = 0)", "",
            "| gamma | format | gain ± SE | trigger part ± SE |", "|---|---|---|---|"]
    for r in rd("inc_t4_D1_tau0_review.csv"):
        if r["gain"] or r["trigger_part"]:
            out.append(f"| {r['gamma']} | {r['format']} | " + (f"{r['gain']} ± {r['se_gain']}" if r["gain"] else "")
                       + " | " + (f"{r['trigger_part']} ± {r['se_trigger_part']}" if r["trigger_part"] else "") + " |")
fn = os.path.join(O, f"table_main{SUF}.md")
open(fn, "w").write("\n".join(out) + "\n")
print("\n".join(out))
