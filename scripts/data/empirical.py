"""Description of the empirical first-round score distribution (no fixed band).

Usage: python3 -I scripts/empirical.py data out
Judges only: the 2001 audience venues (30 cells) are excluded everywhere.
Periods: 2001-2007, 2008-2010, 2015-2019, 2020-2025.
Person key: the short judge name of data/m1_scores.csv, except that the short name used for two
different people (2002-2008 and 2010) is split by data/m1_judges.csv (judge_full).
Exact rationals (Fraction) for counts, means, sum of squared shares; floats only for printed
summaries, entropies, standard deviations, skewness and correlations (no ranking is decided by them).
Outputs (all in out/):
  empirical_hist_<period>.csv, empirical_hist_all.csv   score,count (every integer from min to max)
  empirical_hist_year.csv                               year,score,count
  empirical_dist_stats.csv                              scope-level moments, quantiles, effective labels
  empirical_judge_year.csv                              per judge-year (the column `judge` is the only name column)
  empirical_judge.csv                                   per person across years
  empirical_position.csv                                per period and running-order position
  empirical_top.csv                                     per year: totals of the official 3rd and 4th
  empirical_summary.md
"""
import collections
import csv
import math
import os
import sys
from fractions import Fraction as Fr
from math import comb

# the one short name in m1_scores.csv that is used for two different people (2002-2008 and 2010);
# all other short names map to one person (checked against judge_full in data/m1_judges.csv)
SPLIT_BY_FULL_NAME = {"大竹"}
PERIODS = [("2001-2007", 2001, 2007), ("2008-2010", 2008, 2010), ("2015-2019", 2015, 2019), ("2020-2025", 2020, 2025)]


def period_of(y):
    for name, a, b in PERIODS:
        if a <= y <= b:
            return name
    raise ValueError(y)


def load(d):
    full = {}
    with open(os.path.join(d, "m1_judges.csv"), encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            full[(int(r["year"]), r["judge"])] = r["judge_full"]
    S = collections.defaultdict(lambda: collections.defaultdict(dict))
    order = collections.defaultdict(dict)
    with open(os.path.join(d, "m1_scores.csv"), encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if r["judge"].startswith("一般:"):
                continue
            y = int(r["year"])
            j = r["judge"]
            person = full[(y, j)] if j in SPLIT_BY_FULL_NAME else j
            S[y][person][r["act"]] = int(r["score"])
            order[y][r["act"]] = int(r["order"])
    return S, order


def quart(xs):
    xs = sorted(xs)
    k = len(xs)

    def med(v):
        n = len(v)
        return Fr(v[n // 2]) if n % 2 else Fr(v[n // 2 - 1] + v[n // 2], 2)
    return med(xs[:k // 2]), med(xs), med(xs[(k + 1) // 2:])


def f(x, dig=2):
    x = Fr(x)
    return str(x.numerator) if x.denominator == 1 else f"{float(x):.{dig}f}"


def moments(v):
    n = len(v)
    mu = Fr(sum(v), n)
    m2 = sum((Fr(x) - mu) ** 2 for x in v) / n
    m3 = sum((Fr(x) - mu) ** 3 for x in v) / n
    sd = math.sqrt(m2)
    skew = float(m3) / float(m2) ** 1.5 if m2 else float("nan")
    return mu, m2, sd, skew


def simpson(counter):
    N = sum(counter.values())
    s2 = sum(Fr(c * c, N * N) for c in counter.values())
    unb = Fr(sum(c * (c - 1) for c in counter.values()), N * (N - 1)) if N > 1 else None
    H = -sum((c / N) * math.log(c / N) for c in counter.values() if c)
    return s2, unb, math.exp(H)


def pearson(x, y):
    n = len(x)
    mx, my = sum(x) / n, sum(y) / n
    sxy = sum((a - mx) * (b - my) for a, b in zip(x, y))
    sxx = sum((a - mx) ** 2 for a in x)
    syy = sum((b - my) ** 2 for b in y)
    return sxy / math.sqrt(sxx * syy) if sxx and syy else float("nan")


def ranks(x):
    idx = sorted(range(len(x)), key=lambda i: x[i])
    r = [0.0] * len(x)
    i = 0
    while i < len(idx):
        k = i
        while k + 1 < len(idx) and x[idx[k + 1]] == x[idx[i]]:
            k += 1
        for t in range(i, k + 1):
            r[idx[t]] = (i + k) / 2 + 1
        i = k + 1
    return r


def spearman(x, y):
    return pearson(ranks(x), ranks(y))


def write(path, rows):
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def official_rank(S, order, y, published):
    # totals are the published totals (they include the 2001 audience venues); the tie-break uses the judges
    J = list(S[y])
    acts = list(order[y])
    tot = {a: published[(y, a)] for a in acts}

    def better(a, b):
        if tot[a] != tot[b]:
            return tot[a] > tot[b]
        return sum(S[y][j][a] > S[y][j][b] for j in J) > sum(S[y][j][a] < S[y][j][b] for j in J)
    return sorted(acts, key=lambda a: sum(better(b, a) for b in acts)), tot


def main():
    d, o = sys.argv[1], sys.argv[2]
    S, order = load(d)
    years = sorted(S)
    out = []
    P = out.append
    P("# 実際の得点分布の記述(empirical.py の出力から自動生成)\n")
    P("対象は審査員のセルだけ(2001 年の一般審査員 3 会場 30 セルは除く)。期間: " + ", ".join(p[0] for p in PERIODS) + "。")
    people_years = collections.defaultdict(list)
    for y in years:
        for j in S[y]:
            people_years[j].append(y)
    P(f"人の数 {len(people_years)}、審査員・年 {sum(len(S[y]) for y in years)}。\n")

    # ---------------- 1. distributions
    scopes = [("all", years)] + [(p[0], [y for y in years if p[1] <= y <= p[2]]) for p in PERIODS] + [(str(y), [y]) for y in years]
    drows = []
    hist_year = []
    P("## 1. 得点分布\n")
    P("| 範囲 | セル | 平均 | 標準偏差 | 最小 | 第1四分位 | 中央値 | 第3四分位 | 最大 | 歪度 | 異なる点 | 1/Σp² | exp(H) |")
    P("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for name, ys in scopes:
        v = [s for y in ys for j in S[y] for s in S[y][j].values()]
        c = collections.Counter(v)
        mu, m2, sd, sk = moments(v)
        q = quart(v)
        s2, unb, eH = simpson(c)
        row = dict(scope=name, cells=len(v), mean=f"{float(mu):.3f}", sd=f"{sd:.3f}", min=min(v), q1=f(q[0]),
                   median=f(q[1]), q3=f(q[2]), max=max(v), iqr=f(q[2] - q[0]), skewness=f"{sk:.3f}", distinct=len(c),
                   sum_p2=str(s2), m_eff_simpson=f"{float(1 / s2):.3f}",
                   m_eff_simpson_unbiased=f"{float(1 / unb):.3f}" if unb else "", m_eff_entropy=f"{eH:.3f}")
        drows.append(row)
        P(f"| {name} | {len(v)} | {row['mean']} | {row['sd']} | {min(v)} | {row['q1']} | {row['median']} | {row['q3']} | {max(v)} | {row['skewness']} | {len(c)} | {row['m_eff_simpson']} | {row['m_eff_entropy']} |")
        if name == "all" or name in [p[0] for p in PERIODS]:
            write(os.path.join(o, f"empirical_hist_{name}.csv"),
                  [dict(score=s, count=c[s]) for s in range(min(v), max(v) + 1)])
        if len(ys) == 1:
            hist_year += [dict(year=ys[0], score=s, count=c[s]) for s in range(min(v), max(v) + 1)]
    write(os.path.join(o, "empirical_dist_stats.csv"), drows)
    write(os.path.join(o, "empirical_hist_year.csv"), hist_year)
    P("\n標準偏差・歪度は母集団の式(n で割る)。1/Σp² は逆 Simpson 指数、exp(H) はエントロピーの指数。四分位は下半分・上半分の中央値。\n")
    for name, a, b in PERIODS:
        v = [s for y in years if a <= y <= b for j in S[y] for s in S[y][j].values()]
        c = collections.Counter(v)
        lo, hi = min(v), max(v)
        P(f"- {name} の度数(点:度数): " + ", ".join(f"{s}:{c[s]}" for s in range(lo, hi + 1) if c[s]))
    # share of cells inside central windows per period
    P("")
    for name, a, b in PERIODS:
        v = [s for y in years if a <= y <= b for j in S[y] for s in S[y][j].values()]
        P(f"- {name}: 80〜99 の割合 {sum(80 <= s <= 99 for s in v)}/{len(v)}、85〜95 の割合 {sum(85 <= s <= 95 for s in v)}/{len(v)}、"
          f"90 以上 {sum(s >= 90 for s in v)}/{len(v)}")

    # ---------------- 2/3. judge-years
    year_counter = {y: collections.Counter(s for j in S[y] for s in S[y][j].values()) for y in years}
    person_counter = {p: collections.Counter(s for y in ys for s in S[y][p].values()) for p, ys in people_years.items()}
    year_mean = {y: Fr(sum(year_counter[y][s] * s for s in year_counter[y]), sum(year_counter[y].values())) for y in years}
    jrows = []
    for y in years:
        for j in S[y]:
            sc = S[y][j]
            v = list(sc.values())
            n = len(v)
            c = collections.Counter(v)
            T = sum(comb(k, 2) for k in c.values())
            mu, m2, sd, sk = moments(v)
            own_s2, own_unb, own_eH = simpson(c)
            yc = year_counter[y]
            yc_loo = yc - c
            pc = person_counter[j]
            pc_loo = pc - c
            ys2, yunb, yeH = simpson(yc)
            ls2, lunb, leH = simpson(yc_loo)
            ps2, punb, peH = simpson(pc)
            if sum(pc_loo.values()):
                qs2, qunb, qeH = simpson(pc_loo)
            else:
                qs2 = qunb = None
                qeH = None
            desc = sorted(v, reverse=True)
            top4 = desc[:4]
            jrows.append(dict(
                year=y, period=period_of(y), judge=j, n_years_person=len(people_years[j]), n=n,
                mean=f"{float(mu):.3f}", dev_from_year_mean=f"{float(mu - year_mean[y]):.3f}", sd=f"{sd:.3f}",
                min=min(v), max=max(v), range=max(v) - min(v), distinct=len(c), tie_pairs=T,
                m_eff_own_simpson=f"{float(1 / own_s2):.3f}", m_eff_own_entropy=f"{own_eH:.3f}",
                m_eff_yearpool_simpson=f"{float(1 / ys2):.3f}", m_eff_yearpool_entropy=f"{yeH:.3f}",
                pred_yearpool=f"{float(comb(n, 2) * ys2):.4f}",
                pred_yearpool_loo=f"{float(comb(n, 2) * ls2):.4f}",
                pred_yearpool_loo_unbiased=f"{float(comb(n, 2) * lunb):.4f}",
                m_eff_personpool_simpson=f"{float(1 / ps2):.3f}", m_eff_personpool_entropy=f"{peH:.3f}",
                pred_personpool=f"{float(comb(n, 2) * ps2):.4f}",
                pred_personpool_other_years=f"{float(comb(n, 2) * qs2):.4f}" if qs2 is not None else "",
                pred_personpool_other_years_unbiased=f"{float(comb(n, 2) * qunb):.4f}" if qunb is not None else "",
                top4_has_tie=int(len(set(top4)) < 4), third_eq_fourth=int(desc[2] == desc[3]),
            ))
    write(os.path.join(o, "empirical_judge_year.csv"), jrows)

    P("\n## 2. 有効なラベル数と同点の対\n")
    P("審査員・年ごとの実測の同点の対の数 T を、点の多重集合から作る基準と比べる。範囲(期間)ごとに、多重集合もその範囲の年だけから作る。")
    P("- 衝突確率は偏りのない推定量 θ_U = Σc(c−1)/(N(N−1))(多重集合から非復元で 2 つ引いて同じ点になる確率)を使う。")
    P("  通常の plug-in Σ(c/N)² は独立抽出のもとで E = θ + (1−θ)/N と上に偏るので、参考として「plug-in(偏りあり)」と明記して併記する。")
    P("- 条件つきの無作為配分の基準: 層(範囲全体/年/人)ごとに点の多重集合と各審査員・年の組数を保ち、点を無作為に配ったときの同点の対の期待値。"
      "これは Σ C(n,2)·θ_U(層の多重集合) に厳密に等しい。")
    P("- 自分を除く基準: 同じ年の他の審査員の点、同じ人の範囲内の他の年の点(他の年がある審査員・年だけ)。")
    P("- 自分のその年の点だけを使うと C(n,2)·θ_U = T となり比較にならない。\n")
    P("| 範囲 | 審査員・年 | 実測 ΣT | 無作為配分 範囲全体 | 無作為配分 年ごと | 無作為配分 人ごと | 同年の他の審査員 θ_U | (plug-in、偏りあり) | 同じ人の他の年: 件数, 実測 ΣT, θ_U | (plug-in、偏りあり) |")
    P("|---|---|---|---|---|---|---|---|---|---|")
    bench = []
    corr_lines = []
    scopes2 = PERIODS + [("2015-2025", 2015, 2025), ("all", 2001, 2025)]
    for name, a, b in scopes2:
        ys = [y for y in years if a <= y <= b]
        JY = [(y, j) for y in ys for j in S[y]]
        cnt = lambda pairs: collections.Counter(s for (y, j) in pairs for s in S[y][j].values())

        def thU(c):
            N = sum(c.values())
            return Fr(sum(k * (k - 1) for k in c.values()), N * (N - 1))

        def thP(c):
            N = sum(c.values())
            return Fr(sum(k * k for k in c.values()), N * N)
        Tobs = {(y, j): sum(comb(k, 2) for k in collections.Counter(S[y][j].values()).values()) for y, j in JY}
        nn = {(y, j): len(S[y][j]) for y, j in JY}
        allc = cnt(JY)
        ra_all = sum(comb(nn[g], 2) * thU(allc) for g in JY)
        ra_year = sum(sum(comb(nn[(y, j)], 2) for j in S[y]) * thU(cnt([(y, j) for j in S[y]])) for y in ys)
        persons = sorted({j for y, j in JY})
        ra_person = Fr(0)
        for pp in persons:
            G = [(y, j) for y, j in JY if j == pp]
            c = cnt(G)
            if sum(c.values()) > 1:
                ra_person += sum(comb(nn[g], 2) for g in G) * thU(c)
        yU = yP = Fr(0)
        pU = pP = Fr(0)
        pT = pN = 0
        xs_y, xs_p, Ts, Tp = [], [], [], []
        for y, j in JY:
            own = collections.Counter(S[y][j].values())
            oth = cnt([(y, i) for i in S[y] if i != j])
            u = comb(nn[(y, j)], 2) * thU(oth)
            yU += u
            yP += comb(nn[(y, j)], 2) * thP(oth)
            xs_y.append(float(u))
            Ts.append(Tobs[(y, j)])
            oy = cnt([(yy, j) for yy in ys if yy != y and j in S[yy]])
            if sum(oy.values()) > 1:
                u2 = comb(nn[(y, j)], 2) * thU(oy)
                pU += u2
                pP += comb(nn[(y, j)], 2) * thP(oy)
                pT += Tobs[(y, j)]
                pN += 1
                xs_p.append(float(u2))
                Tp.append(Tobs[(y, j)])
        nJY = len(JY)
        ST = sum(Tobs.values())
        P(f"| {name} | {nJY} | {ST} | {float(ra_all):.2f} | {float(ra_year):.2f} | {float(ra_person):.2f} | {float(yU):.2f} | ({float(yP):.2f}) | "
          f"{pN}, {pT}, {float(pU):.2f} | ({float(pP):.2f}) |")
        bench.append(dict(scope=name, judge_years=nJY, observed_tied_pairs=ST, observed_mean=f"{ST / nJY:.4f}",
                          random_allocation_scope=f"{float(ra_all):.4f}", random_allocation_year=f"{float(ra_year):.4f}",
                          random_allocation_person=f"{float(ra_person):.4f}",
                          same_year_other_judges_unbiased=f"{float(yU):.4f}", same_year_other_judges_plugin_biased=f"{float(yP):.4f}",
                          other_years_judge_years=pN, other_years_observed=pT,
                          same_person_other_years_unbiased=f"{float(pU):.4f}", same_person_other_years_plugin_biased=f"{float(pP):.4f}"))
        cl = [name, f"同年の他の審査員 θ_U (n={len(Ts)}): Pearson {pearson(Ts, xs_y):.3f}, Spearman {spearman(Ts, xs_y):.3f}"]
        if len(Tp) > 2:
            cl.append(f"同じ人の他の年 θ_U (n={len(Tp)}): Pearson {pearson(Tp, xs_p):.3f}, Spearman {spearman(Tp, xs_p):.3f}")
        corr_lines.append(cl)
    write(os.path.join(o, "empirical_ties_benchmark.csv"), bench)
    P("\n1 審査員・年あたり(範囲 2015-2025): 表の値を審査員・年の数で割ったもの(empirical_ties_benchmark.csv)。")
    P("\n相関(T と自分を除く θ_U の予測、審査員・年を単位、記述のみ):\n")
    for cl in corr_lines:
        P(f"- {cl[0]}: " + "; ".join(cl[1:]))
    P("")
    P("| 範囲 | m_eff 年内プール 1/Σp² 四分位 | exp(H) 四分位 | m_eff 審査員プール 1/Σp² 四分位 | 自分のその年だけ 1/Σp² 四分位 |")
    P("|---|---|---|---|---|")
    for name, a, b in [("all", 2001, 2025)] + PERIODS:
        R = [r for r in jrows if a <= r["year"] <= b]

        def qq(key):
            q = quart([Fr(r[key]) for r in R])
            return " / ".join(f(x) for x in q)
        P(f"| {name} | {qq('m_eff_yearpool_simpson')} | {qq('m_eff_yearpool_entropy')} | {qq('m_eff_personpool_simpson')} | {qq('m_eff_own_simpson')} |")
    tc = collections.Counter(r["tie_pairs"] for r in jrows)
    P("\n同点の対の数 T の分布(全審査員・年): " + ", ".join(f"{k}: {tc[k]}" for k in sorted(tc)))

    # used range per period (the judge-year L values are read from out/desc_judge_year.csv of descriptive.py)
    P("\n### 使った幅 m = 最高 − 最低 + 1(結果として使った幅)の期間別\n")
    Lval = {}
    dpath = os.path.join(o, "desc_judge_year.csv")
    if os.path.exists(dpath):
        with open(dpath, encoding="utf-8") as fh:
            for r in csv.DictReader(fh):
                Lval[(int(r["year"]), r["judge"])] = float(r["L"])
    P("| 範囲 | 審査員・年 | m 四分位 | m 最小〜最大 | 異なる点 中央値 | 同点の対 中央値 | 同点なし | m < n | Σ L(n,m) |")
    P("|---|---|---|---|---|---|---|---|---|")
    for name, a, b in PERIODS + [("all", 2001, 2025)]:
        R = [r for r in jrows if a <= r["year"] <= b]
        ms = [r["range"] + 1 for r in R]
        q = quart(ms)
        sl = sum(Lval.get((r["year"], r["judge"] if not r["judge"].startswith("大竹") else "大竹"), 0.0) for r in R)
        P(f"| {name} | {len(R)} | {f(q[0])} / {f(q[1])} / {f(q[2])} | {min(ms)}〜{max(ms)} | {f(quart([r['distinct'] for r in R])[1])} | "
          f"{f(quart([r['tie_pairs'] for r in R])[1])} | {sum(r['tie_pairs'] == 0 for r in R)} | {sum(m < r['n'] for m, r in zip(ms, R))} | {sl:.3f} |")
    # ---------------- 3. between judges
    P("\n## 3. 審査員間の違い\n")
    P("| 年 | 審査員数 | 年の平均 | 審査員の平均点の標準偏差 | 平均点の最小〜最大 | 審査員内の標準偏差の中央値 | 使った幅(最高−最低)の最小〜最大 |")
    P("|---|---|---|---|---|---|---|")
    yb = []
    for y in years:
        R = [r for r in jrows if r["year"] == y]
        means = [Fr(sum(S[y][r['judge']].values()), r["n"]) for r in R]
        mm = sum(means) / len(means)
        sdm = math.sqrt(float(sum((x - mm) ** 2 for x in means) / len(means)))
        yb.append((y, sdm, statistics_median([float(r["sd"]) for r in R])))
        P(f"| {y} | {len(R)} | {float(year_mean[y]):.2f} | {sdm:.2f} | {float(min(means)):.2f}〜{float(max(means)):.2f} | "
          f"{statistics_median([float(r['sd']) for r in R]):.2f} | {min(r['range'] for r in R)}〜{max(r['range'] for r in R)} |")
    prow = []
    for p, ys in sorted(people_years.items(), key=lambda t: (min(t[1]), t[0])):
        R = [r for r in jrows if r["judge"] == p]
        devs = [float(r["dev_from_year_mean"]) for r in R]
        md = sum(devs) / len(devs)
        sdd = math.sqrt(sum((x - md) ** 2 for x in devs) / len(devs)) if len(devs) > 1 else ""
        prow.append(dict(judge=p, years=";".join(map(str, ys)), n_years=len(ys), cells=sum(r["n"] for r in R),
                         mean_dev_from_year_mean=f"{md:.3f}", sd_dev_across_years=f"{sdd:.3f}" if sdd != "" else "",
                         mean_within_sd=f"{sum(float(r['sd']) for r in R) / len(R):.3f}",
                         min_used=min(r["min"] for r in R), max_used=max(r["max"] for r in R),
                         mean_range=f"{sum(r['range'] for r in R) / len(R):.2f}",
                         m_eff_personpool_simpson=R[0]["m_eff_personpool_simpson"]))
    write(os.path.join(o, "empirical_judge.csv"), prow)
    multi = [r for r in prow if r["n_years"] >= 2]
    md_list = [float(r["mean_dev_from_year_mean"]) for r in multi]
    gm = sum(md_list) / len(md_list)
    between = math.sqrt(sum((x - gm) ** 2 for x in md_list) / len(md_list))
    within = [float(r["sd_dev_across_years"]) for r in multi]
    # pooled within-person variance of deviations
    num = den = 0.0
    allv = []
    for r in multi:
        R = [x for x in jrows if x["judge"] == r["judge"]]
        dv = [float(x["dev_from_year_mean"]) for x in R]
        m = sum(dv) / len(dv)
        num += sum((x - m) ** 2 for x in dv)
        den += len(dv)
        allv += dv
    am = sum(allv) / len(allv)
    totv = sum((x - am) ** 2 for x in allv) / len(allv)
    P(f"\n2 年以上出た人 {len(multi)} 人(審査員・年 {len(allv)})。年の平均からのずれ(審査員の平均点 − その年の全審査員の平均)について:")
    P(f"- 人ごとの平均ずれの標準偏差(人の間) {between:.3f}")
    P(f"- 同じ人の年をまたいだずれの標準偏差: 中央値 {statistics_median(within):.3f}、最小 {min(within):.3f}、最大 {max(within):.3f}")
    P(f"- 審査員・年のずれの全分散 {totv:.3f} のうち、人の中(年をまたいだ変動)の分散 {num / den:.3f}(割合 {num / den / totv:.3f})")
    cons = []
    for r in multi:
        R = sorted([x for x in jrows if x["judge"] == r["judge"]], key=lambda x: x["year"])
        for a_, b_ in zip(R, R[1:]):
            cons.append((float(a_["dev_from_year_mean"]), float(b_["dev_from_year_mean"])))
    P(f"- 同じ人の続けて出た 2 回(年が空いても可)のずれの組 {len(cons)} 組の Pearson 相関 {pearson([a for a, b in cons], [b for a, b in cons]):.3f}")
    sdw = [float(r["sd"]) for r in jrows]
    P(f"- 審査員・年の中の標準偏差: 四分位 " + " / ".join(f"{float(x):.2f}" for x in quart([Fr(r['sd']) for r in jrows])))
    for name, a, b in PERIODS:
        sds = [x[1] for x in yb if a <= x[0] <= b]
        P(f"- {name}: 年ごとの「審査員の平均点の標準偏差」の範囲 {min(sds):.2f}〜{max(sds):.2f}")

    # ---------------- 4. position
    P("\n## 4. 出番と点\n")
    posrows = []
    for name, a, b in PERIODS:
        JY = [(y, j) for y in years if a <= y <= b for j in S[y]]
        nmax = max(len(S[y][j]) for y, j in JY)
        pmax = max(s for y, j in JY for s in S[y][j].values())
        pmin = min(s for y, j in JY for s in S[y][j].values())
        P(f"### {name}(審査員・年 {len(JY)}、期間内の全審査員の最高点 {pmax}、最低点 {pmin})\n")
        P("| 出番 | セル | 平均 | 第1四分位 | 中央値 | 第3四分位 | それまでの最高を超えた | それまでの最低を下回った | 最終の最高点までの余白 中央値 | 期間の最高点までの余白 中央値 |")
        P("|---|---|---|---|---|---|---|---|---|---|")
        for k in range(1, nmax + 1):
            vals, up, dn, cnt, room_own, room_per, room_own_bot = [], 0, 0, 0, [], [], []
            for y, j in JY:
                sc = S[y][j]
                seq = sorted(sc, key=lambda a_: order[y][a_])
                if k > len(seq):
                    continue
                s = sc[seq[k - 1]]
                vals.append(s)
                if k >= 2:
                    prev = [sc[a_] for a_ in seq[:k - 1]]
                    up += s > max(prev)
                    dn += s < min(prev)
                    cnt += 1
                    room_own.append(max(sc.values()) - max(prev))
                    room_per.append(pmax - max(prev))
                    room_own_bot.append(min(prev) - min(sc.values()))
            q = quart(vals)
            row = dict(period=name, position=k, cells=len(vals), mean=f"{sum(vals) / len(vals):.3f}", q1=f(q[0]),
                       median=f(q[1]), q3=f(q[2]),
                       exceed_prev_max=f"{up}/{cnt}" if cnt else "", below_prev_min=f"{dn}/{cnt}" if cnt else "",
                       room_to_final_max_median=f(quart(room_own)[1]) if cnt else "",
                       room_to_final_max_mean=f"{sum(room_own) / cnt:.3f}" if cnt else "",
                       room_to_period_max_median=f(quart(room_per)[1]) if cnt else "",
                       room_to_period_max_mean=f"{sum(room_per) / cnt:.3f}" if cnt else "",
                       room_to_final_min_mean=f"{sum(room_own_bot) / cnt:.3f}" if cnt else "")
            posrows.append(row)
            P(f"| {k} | {len(vals)} | {row['mean']} | {row['q1']} | {row['median']} | {row['q3']} | {row['exceed_prev_max']} | "
              f"{row['below_prev_min']} | {row['room_to_final_max_median']} | {row['room_to_period_max_median']} |")
        first = collections.Counter(S[y][j][a_] for y, j in JY for a_ in S[y][j] if order[y][a_] == 1)
        P(f"\n出番 1 の点の度数: " + ", ".join(f"{s}:{first[s]}" for s in sorted(first)) + "\n")
    write(os.path.join(o, "empirical_position.csv"), posrows)
    P("2002〜2016 年は敗者復活の組が最後の出番に固定されている(data/rules.md)。\n")

    # ---------------- 5. top crowding
    P("## 5. 上位の詰まり\n")
    published, fin = {}, {}
    with open(os.path.join(d, "m1_acts.csv"), encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            published[(int(r["year"]), r["act"])] = int(r["total_published"])
            fin[(int(r["year"]), r["act"])] = r["finalist"] == "1"
    trows = []
    for y in years:
        rank, tot = official_rank(S, order, y, published)
        nj = len(S[y]) + (3 if y == 2001 else 0)  # 2001: 7 judges + 3 audience venues in the totals
        trows.append(dict(year=y, period=period_of(y), judges=nj, total_3rd=tot[rank[2]], total_4th=tot[rank[3]],
                          gap=tot[rank[2]] - tot[rank[3]], finalists_match=int(sorted(rank[:3]) == sorted(a for a in order[y] if fin[(y, a)])), gap_per_judge=f"{(tot[rank[2]] - tot[rank[3]]) / nj:.3f}",
                          total_1st=tot[rank[0]], total_last=tot[rank[-1]],
                          spread_per_judge=f"{(tot[rank[0]] - tot[rank[-1]]) / nj:.3f}"))
    write(os.path.join(o, "empirical_top.csv"), trows)
    P("| 範囲 | 審査員・年 | 上位 4 つに同点あり | 3 番目 = 4 番目 | 年 | 合計の 3 位 − 4 位 の差(年ごと) | 審査員 1 人あたり |")
    P("|---|---|---|---|---|---|---|")
    for name, a, b in [("all", 2001, 2025)] + PERIODS:
        R = [r for r in jrows if a <= r["year"] <= b]
        T = [t for t in trows if a <= t["year"] <= b]
        P(f"| {name} | {len(R)} | {sum(r['top4_has_tie'] for r in R)} | {sum(r['third_eq_fourth'] for r in R)} | {len(T)} | "
          + ", ".join(str(t["gap"]) for t in T) + " | " + ", ".join(t["gap_per_judge"] for t in T) + " |")
    P(f"公式の規則で並べた上位 3 組が決勝進出の 3 組と一致した年: {sum(t['finalists_match'] for t in trows)}/{len(trows)}(合計は公表値、2001 年は一般審査員を含む。2001 年は決勝が 2 組で、3 位と 4 位の境は決勝進出の境ではない。2001 年の 1 人あたりは 10 列で割る)")
    g = [t["gap"] for t in trows]
    q = quart(g)
    P(f"\n合計の 3 位 − 4 位 の差(21 年): 最小 {min(g)}、四分位 {f(q[0])} / {f(q[1])} / {f(q[2])}、最大 {max(g)}")
    with open(os.path.join(o, "empirical_summary.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(out) + "\n")
    print("\n".join(out))


def statistics_median(xs):
    xs = sorted(xs)
    n = len(xs)
    return xs[n // 2] if n % 2 else (xs[n // 2 - 1] + xs[n // 2]) / 2


if __name__ == "__main__":
    main()
