"""A: closeness at the cut and running order.  B: style sequence (types from data/styles.csv).

Usage: python3 -I scripts/gapstyle.py data out [n_perm]
Descriptive only; permutation distributions are reported as reference intervals, not as tests.
Running order: positions are permuted only among acts whose position was drawn (the repechage act stays
last in 2002-2016).  Ranks: official rule (published totals; on equal totals the number of judges
scoring one act higher).  Judges only for per-judge quantities (2001 audience venues excluded).
Outputs: out/gap_year.csv, out/gap_adjacent.csv, out/style_acts.csv (no act names), out/style_seq.csv,
         out/gapstyle_summary.md
"""
import collections
import csv
import math
import os
import random
import sys
from fractions import Fraction as Fr

SEED = 20261219


def load(d):
    acts = collections.defaultdict(list)
    with open(os.path.join(d, "m1_acts.csv"), encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            acts[int(r["year"])].append(dict(act=r["act"], pos=int(r["order"]), total=int(r["total_published"]),
                                             revival=r["revival"] == "1", finalist=r["finalist"] == "1"))
    S = collections.defaultdict(lambda: collections.defaultdict(dict))
    with open(os.path.join(d, "m1_scores.csv"), encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if r["judge"].startswith("一般:"):
                continue
            S[int(r["year"])][r["judge"]][r["act"]] = int(r["score"])
    styles = {}
    with open(os.path.join(d, "styles.csv"), encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            styles[(int(r["year"]), r["act"])] = (r["style"], r["style_broad"])
    return acts, S, styles


def order_official(A, Sy):
    J = list(Sy)

    def better(x, y):
        if x["total"] != y["total"]:
            return x["total"] > y["total"]
        return sum(Sy[j][x["act"]] > Sy[j][y["act"]] for j in J) > sum(Sy[j][x["act"]] < Sy[j][y["act"]] for j in J)
    return sorted(A, key=lambda a: sum(better(b, a) for b in A))


def q(xs, lo=0.025, hi=0.975):
    xs = sorted(xs)
    return xs[int(lo * (len(xs) - 1))], xs[int(hi * (len(xs) - 1))]


def write(path, rows):
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def main():
    d, o = sys.argv[1], sys.argv[2]
    nperm = int(sys.argv[3]) if len(sys.argv) > 3 else 10000
    acts, S, styles = load(d)
    years = sorted(acts)
    out = []
    P = out.append
    P("# 境目の接戦と芸風の並び(gapstyle.py の出力から自動生成)\n")
    info = {}
    for y in years:
        A = acts[y]
        n = len(A)
        fixed = y <= 2016 and any(a["revival"] for a in A)
        for a in A:
            a["fixed"] = fixed and a["revival"]
        R = order_official(A, S[y])
        J = list(S[y])
        unresolved = set()
        for i in range(len(R) - 1):
            u, v = R[i], R[i + 1]
            if u["total"] == v["total"] and sum(S[y][j][u["act"]] > S[y][j][v["act"]] for j in J) == sum(S[y][j][u["act"]] < S[y][j][v["act"]] for j in J):
                unresolved.add(i)  # official places are shared: neither act is higher
        cut = 2 if y == 2001 else 3
        assert {a["act"] for a in R[:cut]} == {a["act"] for a in A if a["finalist"]}, y
        ncol = len(S[y]) + (3 if y == 2001 else 0)
        info[y] = dict(A=A, R=R, n=n, ncol=ncol, unresolved=unresolved)
        assert 2 not in unresolved  # the third/fourth boundary is always resolved

    # ================= A. gaps
    P("## A. 合計点の差と出番\n")
    P("差の大小: 3 位 − 4 位 の差 g34 が合計に寄与する列の数(審査員数。2001 は 10)以下なら「小」、超えれば「大」。"
      "2001 年は決勝進出が 2 組で 3 位と 4 位の境が進出の境ではないので (i)(ii) から除く。\n")
    grows = []
    for y in years:
        R = info[y]["R"]
        nc = info[y]["ncol"]
        g = lambda i: R[i - 1]["total"] - R[i]["total"]
        grows.append(dict(year=y, columns=nc, g12=g(1), g23=g(2), g34=g(3), g45=g(4), g34_per_column=f"{g(3) / nc:.3f}",
                          size="small" if g(3) <= nc else "large",
                          third_later=int(R[2]["pos"] > R[3]["pos"]),
                          pair_has_fixed_repechage=int(R[2]["fixed"] or R[3]["fixed"])))
    write(os.path.join(o, "gap_year.csv"), grows)
    for key in ("g23", "g34", "g45"):
        v = sorted(r[key] for r in grows)
        P(f"- {key}(21 年): " + ", ".join(str(x) for x in v) + f"; 中央値 {v[10]}")
    G = [r for r in grows if r["year"] >= 2002]
    for sz in ("small", "large"):
        Rr = [r for r in G if r["size"] == sz]
        Rn = [r for r in Rr if not r["pair_has_fixed_repechage"]]
        P(f"- (i) {sz}: {len(Rr)} 大会(年 " + ", ".join(str(r['year']) for r in Rr) + f")。3 位の組の方が出番が遅い {sum(r['third_later'] for r in Rr)}/{len(Rr)}"
          f"。固定位置の敗者復活組を含む対を除くと {sum(r['third_later'] for r in Rn)}/{len(Rn)}")
    P("")
    for sz in ("small", "large"):
        hi = eq = lo = 0
        for r in G:
            if r["size"] != sz:
                continue
            y = r["year"]
            R = info[y]["R"]
            for j in S[y]:
                a, b = S[y][j][R[2]["act"]], S[y][j][R[3]["act"]]
                hi += a > b
                eq += a == b
                lo += a < b
        P(f"- (ii) {sz}: 審査員ごとの 3 位対 4 位: 3 位に高い点 {hi}、同点 {eq}、4 位に高い点 {lo}(計 {hi + eq + lo})")

    # (iii) adjacent rank pairs
    bins = [("0", lambda x: x == 0), ("(0,1]", lambda x: 0 < x <= 1), ("(1,2]", lambda x: 1 < x <= 2),
            ("(2,4]", lambda x: 2 < x <= 4), (">4", lambda x: x > 4)]

    def adj_stats(pos_of, excl_fixed):
        res = {b: [0, 0] for b, _ in bins}
        for y in years:
            R = info[y]["R"]
            nc = info[y]["ncol"]
            for i in range(len(R) - 1):
                u, v = R[i], R[i + 1]
                if excl_fixed and (u["fixed"] or v["fixed"]):
                    continue
                if i in info[y]["unresolved"]:
                    continue
                gap = Fr(u["total"] - v["total"], nc)
                for b, fn in bins:
                    if fn(gap):
                        res[b][0] += 1
                        res[b][1] += pos_of[y][u["act"]] > pos_of[y][v["act"]]
        return res
    obs_pos = {y: {a["act"]: a["pos"] for a in info[y]["A"]} for y in years}
    rng = random.Random(SEED)
    perms = []
    for _ in range(nperm):
        pp = {}
        for y in years:
            A = info[y]["A"]
            free = [a for a in A if not a["fixed"]]
            slots = [a["pos"] for a in free]
            rng.shuffle(slots)
            pp[y] = {a["act"]: s for a, s in zip(free, slots)}
            for a in A:
                if a["fixed"]:
                    pp[y][a["act"]] = a["pos"]
        perms.append(pp)
    unr = [(y, i + 1) for y in years for i in sorted(info[y]["unresolved"])]
    P(f"\n合計点でも審査員の多数でも決まらない隣接の対(公式に同順位): {len(unr)} 対(年, 上の順位): " + ", ".join(f"{y}:{k}" for y, k in unr) + "。(iii) から除く。")
    P("\n(iii) 隣り合う順位の対のうち、上位の組の方が出番が遅い割合。差は合計点の差 ÷ 列の数(1 人あたり)。"
      f"基準は年内の出番の並べ替え {nperm} 回(seed {SEED})の割合の平均と 2.5〜97.5%。\n")
    arows = []
    for excl in (False, True):
        o_ = adj_stats(obs_pos, excl)
        ps = [adj_stats(pp, excl) for pp in perms]
        tag = "固定位置の敗者復活組を含む対を除く" if excl else "全対"
        P(f"### {tag}\n")
        P("| 1 人あたりの差 | 対の数 | 上位の方が遅い | 割合 | 並べ替えの平均 | 2.5〜97.5% |")
        P("|---|---|---|---|---|---|")
        for b, _ in bins:
            nb, kb = o_[b]
            if nb == 0:
                continue
            sh = [p[b][1] / p[b][0] for p in ps]
            lo_, hi_ = q(sh)
            arows.append(dict(pairs=tag, gap_per_column=b, n_pairs=nb, upper_later=kb, share=f"{kb / nb:.3f}",
                              perm_mean=f"{sum(sh) / len(sh):.3f}", perm_lo=f"{lo_:.3f}", perm_hi=f"{hi_:.3f}"))
            P(f"| {b} | {nb} | {kb} | {kb / nb:.3f} | {sum(sh) / len(sh):.3f} | {lo_:.3f}〜{hi_:.3f} |")
        P("")
    write(os.path.join(o, "gap_adjacent.csv"), arows)

    # ================= B. style sequence
    P("## B. 芸風の並び\n")
    P("種別は data/styles.csv(規則は data/styles_rules.md、得点を読まずに付与)。主 = A/B(他は不明)、広い = A/B/mixed/C(unknown は芸風の節なし)。"
      "z = 審査員・年ごとに標準化した点(母集団の標準偏差)を審査員で平均。nrank = (順位−1)/(n−1)、0 が 1 位。\n")
    rows = []
    for y in years:
        A = sorted(info[y]["A"], key=lambda a: a["pos"])
        J = list(S[y])
        mu = {j: Fr(sum(S[y][j].values()), len(S[y][j])) for j in J}
        sd = {j: math.sqrt(float(sum((x - mu[j]) ** 2 for x in S[y][j].values()) / len(S[y][j]))) for j in J}
        rk = {a["act"]: i for i, a in enumerate(info[y]["R"])}
        for i in info[y]["unresolved"]:  # shared official place: both get the average index
            a1, a2 = info[y]["R"][i]["act"], info[y]["R"][i + 1]["act"]
            rk[a1] = rk[a2] = i + 0.5
        for a in A:
            zs = [float(S[y][j][a["act"]] - mu[j]) / sd[j] for j in J]
            v = [S[y][j][a["act"]] for j in J]
            m = sum(v) / len(v)
            rows.append(dict(year=y, position=a["pos"], n=len(A), style=styles[(y, a["act"])][0],
                             style_broad=styles[(y, a["act"])][1], z=sum(zs) / len(zs),
                             nrank=rk[a["act"]] / (len(A) - 1), finalist=int(a["finalist"]),
                             panel_sd=math.sqrt(sum((x - m) ** 2 for x in v) / len(v)), fixed=int(a["fixed"])))
    write(os.path.join(o, "style_acts.csv"), [dict(r, z=f"{r['z']:.4f}", nrank=f"{r['nrank']:.4f}", panel_sd=f"{r['panel_sd']:.4f}") for r in rows])
    known = {"style": {"A", "B"}, "style_broad": {"A", "B", "mixed", "C"}}
    for key in ("style", "style_broad"):
        for yr_name, yf in (("2001-2025", lambda y: True), ("2015-2025", lambda y: y >= 2015)):
            Rr = [r for r in rows if yf(r["year"])]
            cnt = collections.Counter(r[key] for r in Rr)
            P(f"- {key} {yr_name}: " + ", ".join(f"{k}:{cnt[k]}" for k in sorted(cnt)))
    P("")

    def seq_records(rows_, key, typemap=None):
        by = collections.defaultdict(list)
        for r in rows_:
            by[r["year"]].append(r)
        recs = []
        for y, L in by.items():
            L = sorted(L, key=lambda r: r["position"])
            t = [typemap[y][r["position"]] if typemap else r[key] for r in L]
            for i in range(1, len(L)):
                if t[i] not in known[key] or t[i - 1] not in known[key]:
                    continue
                c = 0
                k = i - 1
                while k >= 0 and t[k] == t[i]:
                    c += 1
                    k -= 1
                recs.append((L[i], t[i], t[i] == t[i - 1], c))
        return recs

    def diff_same(recs, field):
        s = [r[field] for r, t, same, c in recs if same]
        dd = [r[field] for r, t, same, c in recs if not same]
        if not s or not dd:
            return None
        return sum(s) / len(s) - sum(dd) / len(dd)

    srows = []
    for key in ("style", "style_broad"):
        for yr_name, yf in (("2001-2025", lambda y: True), ("2015-2025", lambda y: y >= 2015)):
            Rr = [r for r in rows if yf(r["year"])]
            P(f"### {key}, {yr_name}\n")
            ty = collections.defaultdict(list)
            for r in Rr:
                ty[r[key]].append(r)
            P("種別ごとの平均(種別そのものの違い): " + "; ".join(
                f"{k}: 組 {len(v)}, z {sum(r['z'] for r in v) / len(v):.3f}, nrank {sum(r['nrank'] for r in v) / len(v):.3f}, 通過 {sum(r['finalist'] for r in v)}/{len(v)}"
                for k, v in sorted(ty.items())))
            recs = seq_records(Rr, key)
            P(f"\n直前の組と種別がともに既知の組: {len(recs)}(同じ {sum(1 for x in recs if x[2])}、違う {sum(1 for x in recs if not x[2])})\n")
            if not recs:
                continue
            P("| 区分 | 組 | 平均 z | 平均 nrank | 通過 | 審査員間 sd の平均 |")
            P("|---|---|---|---|---|---|")
            groups = [("直前と違う種別", lambda x: not x[2]), ("直前と同じ(c=1)", lambda x: x[3] == 1),
                      ("同じが 2 組続いた後(c=2)", lambda x: x[3] == 2), ("c≥3", lambda x: x[3] >= 3)]
            for gname, fn in groups:
                L = [x for x in recs if fn(x)]
                if not L:
                    continue
                P(f"| {gname} | {len(L)} | {sum(x[0]['z'] for x in L) / len(L):.3f} | {sum(x[0]['nrank'] for x in L) / len(L):.3f} | "
                  f"{sum(x[0]['finalist'] for x in L)}/{len(L)} | {sum(x[0]['panel_sd'] for x in L) / len(L):.3f} |")
            # within-type comparison (removes the type's own level)
            P("\n種別ごとに分けた「同じ − 違う」の z の差(種別そのものの水準を除く):")
            wt = []
            for k in sorted(known[key]):
                L = [x for x in recs if x[1] == k]
                dz = diff_same(L, "z")
                if dz is not None:
                    ns = sum(1 for x in L if x[2])
                    wt.append((k, dz, ns, len(L) - ns))
                    P(f"- {k}: 同じ {ns}、違う {len(L) - ns}、差 {dz:.3f}")
            # position-stratified: early 2-4, middle 5-7, late 8-10
            P("\n出番の帯 × 現在の種別で層別した「同じ − 違う」の z の差(両方の群がある層だけ、組数で重みづけ):")
            num = den = 0.0
            for band, lo_, hi_ in (("2-4", 2, 4), ("5-7", 5, 7), ("8-10", 8, 10)):
                for k in sorted(known[key]):
                    L = [x for x in recs if x[1] == k and lo_ <= x[0]["position"] <= hi_]
                    dz = diff_same(L, "z")
                    if dz is not None:
                        w = len(L)
                        num += w * dz
                        den += w
                        P(f"- 出番 {band}, {k}: 組 {w}(同じ {sum(1 for x in L if x[2])})、差 {dz:.3f}")
            strat = num / den if den else None
            if strat is not None:
                P(f"- 層の重みつき平均: {strat:.3f}")
            # permutation references
            obs = diff_same(recs, "z")
            obs_sd = diff_same(recs, "panel_sd")
            # (a) keep the type column attached to each act, permute drawn positions
            rng = random.Random(SEED + 7)
            pa, pa_sd = [], []
            by = collections.defaultdict(list)
            for r in Rr:
                by[r["year"]].append(r)
            for _ in range(2000):
                newrows = []
                for y, L in by.items():
                    free = [r for r in L if not r["fixed"]]
                    slots = [r["position"] for r in free]
                    rng.shuffle(slots)
                    for r, s in zip(free, slots):
                        newrows.append(dict(r, position=s))
                    newrows += [r for r in L if r["fixed"]]
                rec2 = seq_records(newrows, key)
                v = diff_same(rec2, "z")
                if v is not None:
                    pa.append(v)
                    pa_sd.append(diff_same(rec2, "panel_sd"))
            # (b) keep positions, permute type labels within year
            pb = []
            for _ in range(2000):
                tm = {}
                for y, L in by.items():
                    lab = [r[key] for r in L]
                    rng.shuffle(lab)
                    tm[y] = {r["position"]: t for r, t in zip(L, lab)}
                rec2 = seq_records(Rr, key, tm)
                v = diff_same(rec2, "z")
                if v is not None:
                    pb.append(v)
            if obs is not None:
                la, ha = q(pa)
                lb, hb = q(pb)
                lsa, hsa = q(pa_sd)
                P(f"\n「直前と同じ − 違う」の平均 z の差: 観測 {obs:.3f}。基準 (a) 種別を組に固定して出番を並べ替え 2,000 回: 平均 {sum(pa) / len(pa):.3f}、2.5〜97.5% {la:.3f}〜{ha:.3f}。"
                  f"基準 (b) 出番を固定して年内で種別を並べ替え 2,000 回: 平均 {sum(pb) / len(pb):.3f}、2.5〜97.5% {lb:.3f}〜{hb:.3f}")
                P(f"審査員間 sd の差(同じ − 違う): 観測 {obs_sd:.3f}、基準 (a) 平均 {sum(pa_sd) / len(pa_sd):.3f}、2.5〜97.5% {lsa:.3f}〜{hsa:.3f}\n")
                srows.append(dict(scheme=key, years=yr_name, n_known_pairs=len(recs), n_same=sum(1 for x in recs if x[2]),
                                  diff_z_same_minus_diff=f"{obs:.4f}", stratified=f"{strat:.4f}" if strat is not None else "",
                                  permA_mean=f"{sum(pa) / len(pa):.4f}", permA_lo=f"{la:.4f}", permA_hi=f"{ha:.4f}",
                                  permB_mean=f"{sum(pb) / len(pb):.4f}", permB_lo=f"{lb:.4f}", permB_hi=f"{hb:.4f}",
                                  diff_panel_sd=f"{obs_sd:.4f}"))
    write(os.path.join(o, "style_seq.csv"), srows)
    P("記述のみ。種別は粗く、記事の現在の記述によるので年ごとの違いを反映しない。")
    with open(os.path.join(o, "gapstyle_summary.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
