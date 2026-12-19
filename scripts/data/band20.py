"""Measurements with the a-priori band 80..99 (m = 20 labels; label = score - 79).

Usage: python3 -I scripts/band20.py data out
Main set: 2015-2025.  Secondary set: 2008-2010 + 2015-2025, excluding any judge-year that has a
score outside 80..99 (listed in the summary).  Judges only (2001 audience venues excluded).
Theory values V(n,20) and the objective-A optimal first labels are recomputed here with the
clairvoyant recursion L (the theory side verified V = L for n <= 16, m <= 260).
Objective-B values are read from ../M1THEORY/band20/ if present (left blank otherwise).
Outputs: out/band20_year.csv, out/band20_hist.csv, out/band20_position.csv, out/band20_judge_year.csv,
         out/band20_summary.md
"""
import collections
import csv
import os
import sys
from fractions import Fraction as Fr
from functools import lru_cache
from math import comb

LO, HI = 80, 99
M = HI - LO + 1


@lru_cache(maxsize=None)
def L(n, m):
    if n == 0:
        return Fr(1)
    if m < n:
        return Fr(0)
    return max(split_value(n, m, a) for a in range(m))


@lru_cache(maxsize=None)
def split_value(n, m, a):
    return sum(L(j, a) * L(n - 1 - j, m - 1 - a) for j in range(n)) / n


def load(d):
    S = collections.defaultdict(lambda: collections.defaultdict(dict))
    order = collections.defaultdict(dict)
    with open(os.path.join(d, "m1_scores.csv"), encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["judge"].startswith("一般:"):
                continue
            y = int(r["year"])
            S[y][r["judge"]][r["act"]] = int(r["score"])
            order[y][r["act"]] = int(r["order"])
    return S, order


def quart(xs):
    xs = sorted(xs)
    k = len(xs)

    def med(v):
        n = len(v)
        return Fr(v[n // 2]) if n % 2 else Fr(v[n // 2 - 1] + v[n // 2], 2)
    return med(xs[:k // 2]), med(xs), med(xs[(k + 1) // 2:])


def f(x):
    x = Fr(x)
    return str(x.numerator) if x.denominator == 1 else f"{float(x):.2f}"


def write(path, rows):
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def main():
    d, o = sys.argv[1], sys.argv[2]
    S, order = load(d)
    years = sorted(S)
    out = []
    P = out.append
    P("# 80〜99 の帯(m = 20)での実測(band20.py の出力から自動生成)\n")

    # ---- 1. per year
    yrows = []
    for y in years:
        v = [s for j in S[y] for s in S[y][j].values()]
        yrows.append(dict(year=y, cells=len(v), in_band=sum(LO <= s <= HI for s in v),
                          share_in_band=f"{sum(LO <= s <= HI for s in v) / len(v):.4f}",
                          min=min(v), max=max(v), n100=sum(s == 100 for s in v), below80=sum(s < 80 for s in v),
                          judge_years_all_in_band=sum(all(LO <= s <= HI for s in S[y][j].values()) for j in S[y]),
                          judge_years=len(S[y])))
    write(os.path.join(o, "band20_year.csv"), yrows)
    P("## 1. 年ごとの帯 80〜99 の占める割合\n")
    P("| 年 | セル | 80〜99 | 割合 | 最小 | 最大 | 100 点 | 80 点未満 | 全点が帯の中の審査員 |")
    P("|---|---|---|---|---|---|---|---|---|")
    for r in yrows:
        P(f"| {r['year']} | {r['cells']} | {r['in_band']} | {r['share_in_band']} | {r['min']} | {r['max']} | {r['n100']} | {r['below80']} | {r['judge_years_all_in_band']}/{r['judge_years']} |")
    out_cells = [(y, j, a, S[y][j][a]) for y in years if y >= 2008 for j in S[y] for a in S[y][j]
                 if not LO <= S[y][j][a] <= HI]
    P("\n2008 年以降で帯の外のセル: " + "; ".join(f"{y} 出番{order[y][a]} {s}点" for y, j, a, s in out_cells))

    main_years = [y for y in years if y >= 2015]
    sec_years = [y for y in years if 2008 <= y <= 2010] + main_years
    sets = {"main": [(y, j) for y in main_years for j in S[y]]}
    sets["secondary"] = [(y, j) for y in sec_years for j in S[y] if all(LO <= s <= HI for s in S[y][j].values())]
    excl = [(y, j) for y in sec_years for j in S[y] if not all(LO <= s <= HI for s in S[y][j].values())]
    P(f"\n主対象 main = 2015–2025: {len(sets['main'])} 審査員・年。副対象 secondary = 2008–2010 + 2015–2025 から帯の外の点を含む審査員・年 {len(excl)} 件を除いた {len(sets['secondary'])} 審査員・年。\n")

    # ---- theory values
    th = {}
    for n in (9, 10):
        V = L(n, M)
        vals = {a + 1: split_value(n, M, a) for a in range(M)}
        best = max(vals.values())
        th[n] = (V, [lab for lab, v in vals.items() if v == best])
    P("## 理論値(m = 20、ラベル k = 点 − 79)\n")
    for n in (9, 10):
        V, firsts = th[n]
        P(f"- n = {n}: 目的 A の最適値 V(n,20) = {V} ≈ {float(V):.4f}。最適な最初のラベル {firsts} = 点 {[lab + 79 for lab in firsts]}")
    bdir = os.path.join(os.path.dirname(os.path.abspath(d)), "..", "M1THEORY", "band20")
    btxt = "(理論の担当の計算待ち。../M1THEORY/band20/ に出たら埋める)"
    if os.path.isdir(bdir) and os.listdir(bdir):
        btxt = "../M1THEORY/band20/ にファイルあり: " + ", ".join(sorted(os.listdir(bdir))) + "(数値は手で確認して転記する)"
    P(f"- 目的 B(同点の対の期待数を最小): {btxt}\n")

    allpos = []
    for tag, JY in sets.items():
        P(f"\n# 対象: {tag}({len(JY)} 審査員・年)\n")
        # ---- 2. histogram
        hist = collections.Counter()
        first = collections.Counter()
        bypos = collections.defaultdict(list)
        for y, j in JY:
            for a, s in S[y][j].items():
                hist[s] += 1
                bypos[order[y][a]].append(s)
                if order[y][a] == 1:
                    first[s] += 1
        if tag == "main":
            write(os.path.join(o, "band20_hist.csv"),
                  [dict(score=s, label=s - 79, all_cells=hist[s], first_act=first[s]) for s in range(LO, HI + 1)])
        P("## 2. 点の分布\n")
        P("| 点 | " + " | ".join(str(s) for s in range(LO, HI + 1)) + " |")
        P("|---|" + "---|" * M)
        P("| 全セル | " + " | ".join(str(hist[s]) for s in range(LO, HI + 1)) + " |")
        P("| 出番 1 | " + " | ".join(str(first[s]) for s in range(LO, HI + 1)) + " |")
        tot = sum(hist.values())
        P(f"\n全セル {tot}。出番 1 のセル {sum(first.values())}、最多は {first.most_common(3)}。"
          f"出番 1 の点が理論の目的 A の最適な最初の点(n=10: {[k + 79 for k in th[10][1]]}, n=9: {[k + 79 for k in th[9][1]]})に一致したセル: "
          f"{sum(first[k + 79] for k in set(th[10][1]) | set(th[9][1]))}\n")
        prow = []
        P("| 出番 | セル | 第1四分位 | 中央値 | 第3四分位 | 平均 |")
        P("|---|---|---|---|---|---|")
        for k in sorted(bypos):
            q = quart(bypos[k])
            prow.append(dict(set=tag, position=k, cells=len(bypos[k]), q1=f(q[0]), median=f(q[1]), q3=f(q[2]),
                             mean=f"{sum(bypos[k]) / len(bypos[k]):.3f}"))
            P(f"| {k} | {len(bypos[k])} | {f(q[0])} | {f(q[1])} | {f(q[2])} | {sum(bypos[k]) / len(bypos[k]):.3f} |")
        allpos += prow
        # ---- 3. ties / distinct per judge-year
        jrows = []
        for y, j in JY:
            sc = S[y][j]
            v = list(sc.values())
            n = len(v)
            cnt = collections.Counter(v)
            seq = sorted(sc, key=lambda a: order[y][a])
            top_margin, bot_margin = [], []
            for k in range(len(seq)):
                prev = [sc[a] for a in seq[:k]]
                top_margin.append(HI - max(prev) if prev else "")
                bot_margin.append(min(prev) - LO if prev else "")
            desc = sorted(v, reverse=True)
            top4 = desc[:4]
            jrows.append(dict(set=tag, year=y, judge=j, n=n, used_min=min(v), used_max=max(v),
                              used_width=max(v) - min(v) + 1, top_margin=HI - max(v), bottom_margin=min(v) - LO,
                              distinct=len(cnt), tie_pairs=sum(comb(c, 2) for c in cnt.values()),
                              V_n20=f"{float(L(n, M)):.6f}",
                              top4_tie_pairs=sum(comb(c, 2) for c in collections.Counter(top4).values()),
                              third_eq_fourth=int(desc[2] == desc[3]),
                              top_margin_before_k=";".join(str(x) for x in top_margin),
                              bottom_margin_before_k=";".join(str(x) for x in bot_margin)))
        if tag == "main":
            write(os.path.join(o, "band20_judge_year.csv"), jrows)
        else:
            write(os.path.join(o, "band20_judge_year_secondary.csv"), jrows)
        P("\n## 3. 審査員・年ごとの同点と異なる点の数\n")
        tc = collections.Counter(r["tie_pairs"] for r in jrows)
        dc = collections.Counter(r["distinct"] for r in jrows)
        P("同点の対の数の分布: " + ", ".join(f"{k}: {tc[k]}" for k in sorted(tc)))
        P("\n異なる点の数の分布: " + ", ".join(f"{k}: {dc[k]}" for k in sorted(dc)))
        q = quart([r["tie_pairs"] for r in jrows])
        P(f"\n同点の対: 四分位 {f(q[0])} / {f(q[1])} / {f(q[2])}、平均 {sum(r['tie_pairs'] for r in jrows) / len(jrows):.3f}")
        for n in (9, 10):
            R = [r for r in jrows if r["n"] == n]
            if R:
                P(f"- n = {n}: {len(R)} 審査員・年、同点の対の平均 {sum(r['tie_pairs'] for r in R) / len(R):.3f}、同点 0 = {sum(r['tie_pairs'] == 0 for r in R)}")
        sv = sum(L(r["n"], M) for r in jrows)
        P(f"- 同点 0 の審査員・年: 実数 {sum(r['tie_pairs'] == 0 for r in jrows)}。Σ V(n,20) = {float(sv):.3f}"
          "(各審査員・年が独立に目的 A の最適戦略で採点した場合の期待件数)")
        # ---- 4. band usage
        P("\n## 4. 帯の使い方\n")
        for key, lab in (("used_width", "使った範囲の幅"), ("used_min", "使った最低点"), ("used_max", "使った最高点"),
                         ("top_margin", "上の余白 99−最高点"), ("bottom_margin", "下の余白 最低点−80")):
            q = quart([r[key] for r in jrows])
            P(f"- {lab}: 最小 {min(r[key] for r in jrows)}, 四分位 {f(q[0])} / {f(q[1])} / {f(q[2])}, 最大 {max(r[key] for r in jrows)}")
        P(f"- 99 点を使った審査員・年 {sum(r['used_max'] == 99 for r in jrows)}、80 点を使った審査員・年 {sum(r['used_min'] == 80 for r in jrows)}")
        P("\n出番 k の直前の余白(それまでの最高点から 99 まで/最低点から 80 まで)の中央値と、出番 k の点がそれまでの範囲の外に出た割合:\n")
        P("| 出番 k | 上の余白 中央値 | 下の余白 中央値 | 最高点を更新 | 最低点を更新 |")
        P("|---|---|---|---|---|")
        nmax = max(r["n"] for r in jrows)
        for k in range(2, nmax + 1):
            tm, bm, up, dn, cnt = [], [], 0, 0, 0
            for y, j in JY:
                sc = S[y][j]
                seq = sorted(sc, key=lambda a: order[y][a])
                if k > len(seq):
                    continue
                prev = [sc[a] for a in seq[:k - 1]]
                s = sc[seq[k - 1]]
                tm.append(HI - max(prev))
                bm.append(min(prev) - LO)
                up += s > max(prev)
                dn += s < min(prev)
                cnt += 1
            P(f"| {k} | {f(quart(tm)[1])} | {f(quart(bm)[1])} | {up}/{cnt} | {dn}/{cnt} |")
        P("\n上位の詰まり(各審査員の上位 4 つの点。審査員自身の順位で、公式の上位 3 組とは限らない):\n")
        t4 = collections.Counter(r["top4_tie_pairs"] for r in jrows)
        P("- 上位 4 つの点の中の同点の対の数: " + ", ".join(f"{k}: {t4[k]}" for k in sorted(t4)))
        P(f"- 3 番目と 4 番目の点が同じ審査員・年: {sum(r['third_eq_fourth'] for r in jrows)}/{len(jrows)}")
        # official first-round 3rd and 4th place (sum, ties broken by #judges preferring)
        eq34 = gt34 = lt34 = 0
        fin_tie = 0
        for y, j in JY:
            full = {a: {jj: S[y][jj][a] for jj in S[y]} for a in order[y]}
            Jall = list(S[y])
            tot = {a: sum(full[a].values()) for a in full}

            def better(a, b):
                if tot[a] != tot[b]:
                    return tot[a] > tot[b]
                return sum(full[a][x] > full[b][x] for x in Jall) > sum(full[a][x] < full[b][x] for x in Jall)
            rank = sorted(full, key=lambda a: sum(better(b, a) for b in full))
            a3, a4 = rank[2], rank[3]
            v3, v4 = S[y][j][a3], S[y][j][a4]
            eq34 += v3 == v4
            gt34 += v3 > v4
            lt34 += v3 < v4
            fins = rank[:3]
            fin_tie += any(S[y][j][a] == S[y][j][b] for a in fins for b in rank[3:])
        P(f"- 公式の 3 位通過の組と 4 位の組への点(審査員ごと): 3 位 > 4 位 {gt34}、同点 {eq34}、3 位 < 4 位 {lt34}(計 {len(JY)})")
        P(f"- 決勝進出 3 組のどれかと、進出しなかった組のどれかに同じ点をつけた審査員・年: {fin_tie}/{len(JY)}")
    with open(os.path.join(o, "band20_summary.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(out) + "\n")
    write(os.path.join(o, "band20_position.csv"), allpos)
    print("\n".join(out))


if __name__ == "__main__":
    main()
