"""Tables for rank/section_rank.md, read from rank/out/ (a_year.csv, a_pooled.csv, a_size_<model>.csv, b_year.csv,
b_size.csv).  No computation beyond reading, counting and order statistics.
Usage: python3 -I rank/summarize.py rank/out      ->  rank/out/tables_for_section.md
Full-procedure pooled p: (1 + #{null pools with z-sum at least as extreme}) / (R + 1); two-sided for topbot (twice
the smaller tail, capped at 1).  Holm's adjustment over the nine calibrated pooled tests of Part A.
"""
import csv
import os
import statistics
import sys

STAT_A = ("cycles", "tau_het", "topbot")
SIDE = {"cycles": "upper", "tau_het": "upper", "topbot": "two"}
MODELS = ("mallows", "pl", "thurstone")


def rd(o, name):
    p = os.path.join(o, name)
    if not os.path.exists(p):
        return None
    with open(p, encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def full_p(obs, null, side):
    R = len(null)
    hi = (1 + sum(z >= obs - 1e-12 for z in null)) / (R + 1)
    if side == "upper":
        return hi
    lo = (1 + sum(z <= obs + 1e-12 for z in null)) / (R + 1)
    return min(1.0, 2 * min(lo, hi))


def holm(ps):
    k = len(ps)
    order = sorted(range(k), key=lambda i: ps[i])
    adj, run = [0.0] * k, 0.0
    for r, i in enumerate(order):
        run = max(run, min(1.0, (k - r) * ps[i]))
        adj[i] = run
    return adj


def crit(null, side, level=0.05):
    """Rejection region of the full-procedure reference: returns a function z -> rejected."""
    return lambda z: full_p(z, null, side) <= level


def main():
    o = sys.argv[1]
    A = rd(o, "a_year.csv")
    PO = {(r["model"], r["statistic"]): r for r in rd(o, "a_pooled.csv")}
    out = ["# 論文用の表(summarize.py の出力)\n", "## Table A.1\n",
           "| year | acts × judges | θ | separating set | PL log-worth SD (MAP) | Thurstone μ SD (MAP) | largest log-likelihood (MLE) | Thurstone c* |",
           "|---|---|---|---|---|---|---|---|"]
    best, low = {}, {}
    for r in A:
        sep = r["separating_sets"] or "—"
        if not r["separating_sets"]:
            ll = {"Mallows": float(r["ll_mallows"]), "PL": float(r["ll_pl_mle"]), "Thurstone": float(r["ll_thurstone_mle"])}
            b = max(ll, key=ll.get)
            best[b] = best.get(b, 0) + 1
            lw = min(ll, key=ll.get)
            low[lw] = low.get(lw, 0) + 1
        else:
            b = "— (no finite MLE)"
        out.append(f"| {r['year']} | {r['acts']} × {r['judges']} | {float(r['mallows_theta']):.3f} | {sep} | {float(r['pl_map_logworth_sd']):.2f} | "
                   f"{float(r['thurstone_map_mu_sd']):.2f} | {b} | {float(r['thurstone_cal_scale']):.3f} |")
    nsep = sum(bool(r["separating_sets"]) for r in A)
    out.append(f"\n分離のある大会: {nsep}、分離のない大会での最大対数尤度: {best}、最小: {low}")
    for name, L in (("2001–2010", [r for r in A if int(r["year"]) <= 2010]), ("2015–2025", [r for r in A if int(r["year"]) >= 2015])):
        ns = [r for r in L if not r["separating_sets"]]
        out.append(f"{name}: θ の中央値 {statistics.median(float(r['mallows_theta']) for r in L):.6f}、Thurstone μ SD (MAP) の中央値 "
                   f"{statistics.median(float(r['thurstone_map_mu_sd']) for r in L):.3f}、分離のない {len(ns)} 大会の Thurstone MLE SD の中央値 "
                   f"{statistics.median(float(r['thurstone_mle_mu_sd']) for r in ns):.3f}")
    cs = [float(r["thurstone_cal_scale"]) for r in A]
    out.append(f"Thurstone c*: 中央値 {statistics.median(cs):.3f}、範囲 {min(cs):.3f}〜{max(cs):.3f}、1 未満 {sum(c < 1 for c in cs)}/21")
    for m in ("mallows", "pl"):
        v = [float(r[f"{m}_cal_scale"]) for r in A]
        out.append(f"{m} c*: 中央値 {statistics.median(v):.3f}、範囲 {min(v):.3f}〜{max(v):.3f}")

    # size / power
    SZ = {m: rd(o, f"a_size_{m}.csv") for m in MODELS}
    out += ["\n## Table A.2(較正した基準、観測値)\n",
            "| model | statistic | contests p<.05 | min p | z-sum | pooled p (replicate sum) | pooled p (full procedure, R null pools) |", "|---|---|---|---|---|---|---|"]
    allp, labels = [], []
    for m in MODELS:
        for st in STAT_A:
            r = PO[(m + "_cal", st)]
            fp = "—"
            if SZ[m]:
                null = [float(x["z_sum"]) for x in SZ[m] if x["kind"] == "null" and x["statistic"] == st]
                fpv = full_p(float(r["z_sum"]), null, SIDE[st])
                fp = f"{fpv:.4f} (R={len(null)})"
                allp.append(fpv)
                labels.append(f"{m} {st}")
            out.append(f"| {m} | {st} | {r['contests_p_lt_05']} | {r['min_p']} | {float(r['z_sum']):.2f} | {r['p_replicate_sum']} | {fp} |")
    if len(allp) == 9:
        out.append("\nHolm(9 検定、full procedure の p): " + ", ".join(f"{l} {a:.4f}" for l, a in zip(labels, holm(allp))))
    t = [x for x in rd(o, "a_tests.csv") if x["model"].endswith("_cal") and x["statistic"] in STAT_A]
    for m in MODELS:
        for st in STAT_A:
            ps = sorted((float(x["p"]), x["year"]) for x in t if x["model"] == m + "_cal" and x["statistic"] == st)
            out.append(f"{m} {st}: 最小の p {ps[0][0]:.4f}({ps[0][1]})、Holm 21 大会 {min(holm([p for p, _ in ps])):.4f}")
    for y in ("2003", "2004"):
        rr = [x for x in t if x["year"] == y and x["model"] == "mallows_cal" and x["statistic"] == "topbot"][0]
        out.append(f"{y} Mallows_cal topbot: 実測 {float(rr['observed']):.4f}、予測平均 {float(rr['sim_mean']):.4f}、p {rr['p']}")
    out += ["\n## Table A.3(大きさと検出力、5% 水準)\n",
            "| model | statistic | null: per-contest rate | null: expected contests p<.05 of 21 | null: pools rejected (replicate sum) | null z-sum mean / SD | alt: per-contest rate | alt: pools rejected (replicate sum) | alt: pools rejected (full procedure) |",
            "|---|---|---|---|---|---|---|---|---|"]
    for m in MODELS:
        if not SZ[m]:
            continue
        for st in STAT_A + ("tau_mean",):
            nu = [x for x in SZ[m] if x["kind"] == "null" and x["statistic"] == st]
            al = [x for x in SZ[m] if x["kind"] == "alt" and x["statistic"] == st]
            side = SIDE.get(st, "two")
            nr = sum(int(x["contests_p_lt_05"]) for x in nu)
            nz = [float(x["z_sum"]) for x in nu]
            ar = sum(int(x["contests_p_lt_05"]) for x in al)
            rej = crit(nz, side)
            out.append(f"| {m} | {st} | {nr}/{21 * len(nu)} = {nr / (21 * len(nu)):.4f} | {21 * nr / (21 * len(nu)):.2f} | "
                       f"{sum(float(x['p_pooled_replicate_sum']) < 0.05 for x in nu)}/{len(nu)} | {statistics.mean(nz):.2f} / {statistics.pstdev(nz):.2f} | "
                       f"{ar}/{21 * len(al)} = {ar / max(1, 21 * len(al)):.4f} | {sum(float(x['p_pooled_replicate_sum']) < 0.05 for x in al)}/{len(al)} | "
                       f"{sum(rej(float(x['z_sum'])) for x in al)}/{len(al)} |")
        # null distribution of the number of contests with p < .05
        for st in STAT_A:
            cnt = [int(x["contests_p_lt_05"]) for x in SZ[m] if x["kind"] == "null" and x["statistic"] == st]
            obs = int(PO[(m + "_cal", st)]["contests_p_lt_05"])
            out.append(f"{m} {st}: null で p<.05 の大会数の分布 平均 {statistics.mean(cnt):.2f}、観測 {obs} 以上の割合 {sum(c >= obs for c in cnt)}/{len(cnt)}")

    B = rd(o, "b_year.csv")
    out += ["\n## Table B.1\n", "| year | acts × judges | share of axis 1 | share of axis 2 | r2 | p(r2), one-factor |", "|---|---|---|---|---|---|"]
    for r in B:
        out.append(f"| {r['year']} | {r['acts']} × {r['judges']} | {float(r['share1']):.3f} | {float(r['share2']):.3f} | {float(r['r2']):.3f} | {float(r['p_r2_cal']):.3f} |")
    BS = rd(o, "b_size.csv")
    if BS:
        out += ["\n## Table B.2(r2 の大きさと検出力)\n",
                "| δ | share of the added term δ²/(1+δ²) | per-contest rate | pools rejected (replicate sum) | pools rejected (full procedure) | z-sum mean / SD |", "|---|---|---|---|---|---|"]
        null = [float(x["z_sum"]) for x in BS if float(x["delta"]) == 0]
        rej = crit(null, "upper")
        for dlt in sorted({float(x["delta"]) for x in BS}):
            L = [x for x in BS if float(x["delta"]) == dlt]
            k = sum(int(x["contests_p_lt_05"]) for x in L)
            zz = [float(x["z_sum"]) for x in L]
            out.append(f"| {dlt} | {dlt ** 2 / (1 + dlt ** 2):.4f} | {k}/{21 * len(L)} = {k / (21 * len(L)):.4f} | "
                       f"{sum(float(x['p_pooled_replicate_sum']) < 0.05 for x in L)}/{len(L)} | {sum(rej(z) for z in zz)}/{len(L)} | "
                       f"{statistics.mean(zz):.2f} / {statistics.pstdev(zz):.2f} |")
        zo = 0.0
        with open(os.path.join(o, "b_summary.md"), encoding="utf-8") as fh:
            for line in fh:
                if "縮小あり" in line and "z の和" in line:
                    zo = float(line.split("z の和 ")[1].split("、")[0])
        out.append(f"\n観測の r2 z の和 {zo:.3f}、full procedure の片側 p = {full_p(zo, null, 'upper'):.4f}(R={len(null)})")
        cnt = [int(x["contests_p_lt_05"]) for x in BS if float(x["delta"]) == 0]
        obs = sum(float(r["p_r2_cal"]) < 0.05 for r in B)
        out.append(f"null で p<.05 の大会数: 平均 {statistics.mean(cnt):.2f}、観測 {obs} 以上の割合 {sum(c >= obs for c in cnt)}/{len(cnt)}")
    with open(os.path.join(o, "tables_for_section.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
