"""Build section_sim2.md from section_sim2_src.md: every {{TABLE_x}} is replaced by a table generated here from
the CSV outputs (numbers are copied by the program, not by hand).
Usage: python3 make_section.py   (after sum_real.py, sum_power.py, sum_pareto.py)"""
import csv, os, re
import numpy as np

O = "out"
SIM = os.path.join("out", "sim1")   # copies of the sim/ outputs used here


def rd(fn):
    return list(csv.DictReader(open(fn)))


def idx(rows, *keys):
    return {tuple(r[k] for k in keys): r for r in rows}


FMTS = ["F1", "F2", "F3(h=2)", "F4(h=2,b=1)", "F4(h=2,b=4)", "F5"]
FN = {"F1": "F1", "F2": "F2", "F3(h=2)": "F3", "F4(h=2,b=1)": "F4, $b=1$", "F4(h=2,b=4)": "F4, $b=4$", "F5": "F5"}
pm = lambda r, a, b: f"{r[a]} ± {r[b]}"


def t_real():
    o0 = idx(rd(os.path.join(SIM, "inc_t4_D3_tau0_review.csv")), "gamma", "format")
    o2 = idx(rd(os.path.join(O, "inc_K2_t4_D3_tau0_review_s6120101.csv")), "gamma", "format")
    n0 = idx(rd(os.path.join(O, "real_t4_N.csv")), "gamma", "format")
    n2 = idx(rd(os.path.join(O, "real_t4_N_K2.csv")), "gamma", "format")
    L = ["| $\\gamma$ | format | oracle grid | (N) policy | (N) − oracle | oracle, $K=2$ | (N) policy, $K=2$ | (N) − oracle, $K=2$ |",
         "|---|---|---|---|---|---|---|---|"]
    for g in ("0.0", "0.5"):
        for f in FMTS:
            c = []
            for o, n in ((o0, n0), (o2, n2)):
                a, b = o[(g, f)], n[(g, f)]
                d = float(b["gain"]) - float(a["gain"]); s = np.hypot(float(b["se_gain"]), float(a["se_gain"]))
                c += [pm(a, "gain", "se_gain"), pm(b, "gain", "se_gain"), f"{d:.4f} ± {s:.4f}"]
            L.append(f"| {float(g):g} | {FN[f]} | " + " | ".join(c) + " |")
    return "\n".join(L)


def t_real_trig():
    o0 = idx(rd(os.path.join(SIM, "inc_t4_D3_tau0_review.csv")), "gamma", "format")
    n0 = idx(rd(os.path.join(O, "real_t4_N.csv")), "gamma", "format")
    L = ["| $\\gamma$ | " + " | ".join(FN[f] for f in FMTS[1:]) + " |", "|---|" + "---|" * 5]
    for g in ("0.0", "0.25", "0.5"):
        L.append(f"| {float(g):g} | " + " | ".join(f"{n0[(g, f)]['trigger_part']} ± {n0[(g, f)]['se_trigger_part']} "
                                                     f"({o0[(g, f)]['trigger_part']})" for f in FMTS[1:]) + " |")
    return "\n".join(L)


def t_coal():
    d = idx(rd(os.path.join(O, "coal_t4.csv")), "gamma", "format", "scenario")
    L = ["| $\\gamma$ | format | honest P(T adv.) | 1 judge | 2 judges | 3 judges | opposed, mirror | opposed, T only | interaction, T only | Δ err, 1 judge | Δ err, 3 judges |",
         "|---|---|---|---|---|---|---|---|---|---|---|"]
    for g in ("0.0", "0.5"):
        for f in FMTS:
            x = lambda sc, a="d_p_T", b="se_d_p_T": pm(d[(g, f, sc)], a, b)
            L.append(f"| {float(g):g} | {FN[f]} | {d[(g, f, 'honest')]['p_T']} | {x('k1')} | {x('k2')} | {x('k3')} | {x('opp')} | "
                     f"{x('oppT')} | {x('oppT-k1-negT (interaction)')} | {x('k1', 'd_wrong', 'se_d_wrong')} | {x('k3', 'd_wrong', 'se_d_wrong')} |")
    return "\n".join(L)


def t_power():
    t = open(os.path.join(O, "table_power.md")).read().strip()
    t = t.replace("F3(h=2)", "F3").replace("F4(h=2,b=1)", "F4, $b=1$").replace("F4(h=2,b=4)", "F4, $b=4$")
    t = t.replace("| raw |", "| as §12.12 |").replace("| norm |", "| normalised |")
    t = t.replace("| first |", "| first round only |").replace("| rr |", "| re-review only |")
    return t.replace("γ", "$\\gamma$")


def t_conf():
    return open(os.path.join(O, "table_conf.md")).read().strip().replace("as §12.12", "as AMR-2026-007, §12.12")


def t_pareto():
    R = rd(os.path.join(O, "pareto.csv"))
    L = ["| $\\gamma$ | F1: err, F (cv), gain | lowest err among variants | variants with err and F both below F1 (2 SE) | lowest gain among variants | variants with gain ≤ F1 | Pareto front (of 131) |",
         "|---|---|---|---|---|---|---|"]
    for g in ("0.0", "0.25", "0.5"):
        rows = [r for r in R if r["gamma"] == g]
        f1 = [r for r in rows if r["format"] == "F1"][0]
        oth = [r for r in rows if r is not f1]
        V = lambda r, k: float(r[k])
        two = [r for r in oth if V(f1, "err") - V(r, "err") > 2 * np.hypot(V(r, "se_err"), V(f1, "se_err"))
               and V(f1, "F_cv") - V(r, "F_cv") > 2 * np.hypot(V(r, "se_F"), V(f1, "se_F"))]
        le = min(oth, key=lambda r: V(r, "err")); lg = min(oth, key=lambda r: V(r, "gain"))
        v = np.array([[V(r, "err"), V(r, "F_cv"), V(r, "gain")] for r in rows])
        front = sum(1 for i in range(len(rows)) if not any((v[j] <= v[i]).all() and (v[j] < v[i]).any() for j in range(len(rows))))
        nle = sum(1 for r in oth if V(r, "gain") <= V(f1, "gain"))
        L.append(f"| {float(g):g} | {f1['err']}, {f1['F_cv']}, {f1['gain']} | {le['format']}: {le['err']}, {le['F_cv']}, {le['gain']} | {len(two)} | "
                 f"{lg['format']}: {lg['err']}, {lg['F_cv']}, {lg['gain']} | {nle} | {front} |")
    return "\n".join(L)


T = dict(TABLE_REAL=t_real(), TABLE_REAL_TRIG=t_real_trig(), TABLE_COAL=t_coal(), TABLE_CONF=t_conf(), TABLE_PARETO=t_pareto())
src = open("section_sim2_src.md").read()
for k, v in T.items():
    assert src.count("{{" + k + "}}") == 1, k
    src = src.replace("{{" + k + "}}", v)
assert "{{" not in src
open("section_sim2.md", "w").write(src)
print("written section_sim2.md")
