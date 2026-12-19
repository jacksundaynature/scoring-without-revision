"""Running order and first-round outcome (descriptive; no new hypothesis test).

Usage: python3 -I scripts/order.py data out [n_perm]
Totals: published totals (2001 includes the three audience venues).  First-round rank: official rule
(total, then the number of judges scoring one act above the other); tied acts get the average rank.
Pass = reached the final round (top 3; top 2 in 2001).
Running order: drawn in advance (2001-2016) or drawn live act by act (2017-); the repechage act was fixed
last in 2002-2016 (data/rules.md).  Permutations are within year and only among the acts whose position
was drawn (in 2002-2016 the repechage act stays last).
Outputs: out/order_position.csv, out/order_year.csv, out/order_act_repeat.csv, out/order_reaction.csv,
         out/order_panel_sd.csv, out/order_summary.md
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
            S[int(r["year"])][r["judge"]][r["act"]] = int(r["score"])
    return acts, S


def first_round_rank(A, Sy):
    J = [j for j in Sy if not j.startswith("一般:")]
    tot = {a["act"]: a["total"] for a in A}

    def better(x, y):
        if tot[x] != tot[y]:
            return tot[x] > tot[y]
        return sum(Sy[j][x] > Sy[j][y] for j in J) > sum(Sy[j][x] < Sy[j][y] for j in J)
    names = list(tot)
    rank = {}
    for x in names:
        above = sum(better(y, x) for y in names)
        same = sum(1 for y in names if y != x and not better(y, x) and not better(x, y))
        rank[x] = Fr(2 * above + same + 2, 2)  # average of above+1 .. above+same+1
    return rank


def pearson(x, y):
    n = len(x)
    mx, my = sum(x) / n, sum(y) / n
    sxy = sum((a - mx) * (b - my) for a, b in zip(x, y))
    sxx = sum((a - mx) ** 2 for a in x)
    syy = sum((b - my) ** 2 for b in y)
    return sxy / math.sqrt(sxx * syy) if sxx and syy else 0.0


def write(path, rows):
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def slope(x, y):
    n = len(x)
    mx, my = sum(x) / n, sum(y) / n
    sxx = sum((a - mx) ** 2 for a in x)
    return sum((a - mx) * (b - my) for a, b in zip(x, y)) / sxx


def ols2(x1, x2, y):
    # y = a + b1 x1 + b2 x2 by normal equations on centred data
    n = len(y)
    m1, m2, my = sum(x1) / n, sum(x2) / n, sum(y) / n
    a = [v - m1 for v in x1]
    b = [v - m2 for v in x2]
    c = [v - my for v in y]
    s11 = sum(v * v for v in a)
    s22 = sum(v * v for v in b)
    s12 = sum(u * v for u, v in zip(a, b))
    s1y = sum(u * v for u, v in zip(a, c))
    s2y = sum(u * v for u, v in zip(b, c))
    det = s11 * s22 - s12 * s12
    return (s1y * s22 - s2y * s12) / det, (s2y * s11 - s1y * s12) / det


def main():
    d, o = sys.argv[1], sys.argv[2]
    nperm = int(sys.argv[3]) if len(sys.argv) > 3 else 20000
    acts, S = load(d)
    years = sorted(acts)
    out = []
    P = out.append
    P("# 出番と通過・順位(order.py の出力から自動生成)\n")

    # ---- per-year table and checks
    info = {}
    yrows = []
    for y in years:
        A = sorted(acts[y], key=lambda a: a["pos"])
        n = len(A)
        rank = first_round_rank(A, S[y])
        cut = 2 if y == 2001 else 3
        fin_by_rank = {a["act"] for a in A if rank[a["act"]] <= cut}
        assert fin_by_rank == {a["act"] for a in A if a["finalist"]}, y
        rev = [a for a in A if a["revival"]]
        fixed_last = bool(rev) and y <= 2016
        if fixed_last:
            assert rev[0]["pos"] == n, y
        tots = [a["total"] for a in A]
        mu = Fr(sum(tots), n)
        sd = math.sqrt(float(sum((t - mu) ** 2 for t in tots) / n))
        for a in A:
            a["rank"] = rank[a["act"]]
            a["nrank"] = (rank[a["act"]] - 1) / Fr(n - 1)
            a["z"] = float(a["total"] - mu) / sd
            a["fixed"] = fixed_last and a["revival"]
        info[y] = dict(A=A, n=n, cut=cut, fixed_last=fixed_last)
        first = A[0]
        yrows.append(dict(year=y, n=n, cut=cut, revival_fixed_last=int(fixed_last),
                          draw=("事前抽選" if y <= 2016 else "当日の笑神籤"),
                          finalist_positions=";".join(str(a["pos"]) for a in A if a["finalist"]),
                          first_act_rank=f"{float(first['rank']):g}", revival_position=rev[0]["pos"] if rev else "",
                          revival_rank=f"{float(rev[0]['rank']):g}" if rev else "",
                          corr_position_rank=f"{pearson([a['pos'] for a in A], [float(a['rank']) for a in A]):.3f}"))
    write(os.path.join(o, "order_year.csv"), yrows)
    P("公式の規則で計算した 1 回戦の順位から、21 大会すべての決勝進出組が再現される(assert)。2002〜2016 年の敗者復活組は 15 大会とも最後の出番(assert)。\n")

    # ---- 1. pass by position
    groups = [("2002-2010", lambda y: 2002 <= y <= 2010), ("2015-2025", lambda y: y >= 2015),
              ("2002-2025", lambda y: y >= 2002)]
    prow = []
    P("## 1. 出番ごとの通過(上位 3 組。2001 年は別)\n")
    for gname, g in groups:
        for excl in (False, True):
            tag = gname + ("(固定位置の敗者復活組を除く)" if excl else "")
            cnt = collections.Counter()
            pas = collections.Counter()
            exp = collections.defaultdict(Fr)
            for y in years:
                if not g(y):
                    continue
                I = info[y]
                pool = [a for a in I["A"] if not (excl and a["fixed"])]
                for a in pool:
                    cnt[a["pos"]] += 1
                    pas[a["pos"]] += a["finalist"]
                    exp[a["pos"]] += Fr(sum(b["finalist"] for b in pool), len(pool))
            P(f"### {tag}\n")
            P("| 出番 | 出場 | 通過 | 通過率 | 出番に関係なく通過する場合の期待通過数 |")
            P("|---|---|---|---|---|")
            for k in sorted(cnt):
                P(f"| {k} | {cnt[k]} | {pas[k]} | {pas[k] / cnt[k]:.3f} | {float(exp[k]):.2f} |")
                prow.append(dict(group=tag, position=k, entries=cnt[k], passed=pas[k],
                                 pass_rate=f"{pas[k] / cnt[k]:.3f}", expected_passed=f"{float(exp[k]):.3f}"))
            # halves
            fh_c = fh_p = sh_c = sh_p = 0
            for y in years:
                if not g(y):
                    continue
                I = info[y]
                n = I["n"]
                for a in I["A"]:
                    if excl and a["fixed"]:
                        continue
                    if a["pos"] <= n // 2:
                        fh_c += 1
                        fh_p += a["finalist"]
                    elif a["pos"] > (n + 1) // 2:
                        sh_c += 1
                        sh_p += a["finalist"]
            P(f"\n前半(出番 ≤ n/2 の切り捨て)の通過 {fh_p}/{fh_c}、後半(出番 > n/2 の切り上げ)の通過 {sh_p}/{sh_c}(n=9 の年の出番 5 はどちらにも入れない)\n")
    write(os.path.join(o, "order_position.csv"), prow)
    A01 = info[2001]["A"]
    P("2001 年(10 組、上位 2 組): 通過した出番 " + ", ".join(str(a["pos"]) for a in A01 if a["finalist"]) + "\n")
    rv = [(y, a) for y in years for a in info[y]["A"] if a["revival"]]
    P(f"敗者復活組: 2002〜2016 年(最後に固定)で通過 {sum(a['finalist'] for y, a in rv if y <= 2016)}/{sum(1 for y, a in rv if y <= 2016)}、"
      f"2017〜2025 年(抽選)で通過 {sum(a['finalist'] for y, a in rv if y >= 2017)}/{sum(1 for y, a in rv if y >= 2017)}、"
      f"2017〜2025 年の出番 " + ", ".join(f"{y}:{a['pos']}" for y, a in rv if y >= 2017) + "\n")
    fa = [(y, info[y]["A"][0]) for y in years]
    P("出番 1 の組の 1 回戦順位: " + ", ".join(f"{y}:{float(a['rank']):g}/{info[y]['n']}" for y, a in fa))
    P(f"出番 1 の組の通過: 2002〜2010 {sum(a['finalist'] for y, a in fa if 2002 <= y <= 2010)}/9、2015〜2025 {sum(a['finalist'] for y, a in fa if y >= 2015)}/11\n")

    # ---- 2. rank distribution by position
    P("## 2. 出番ごとの順位と標準化した合計点\n")
    P("| 範囲 | 出番 | 組 | 平均順位 | 平均正規化順位 (r−1)/(n−1) | 平均 z | 順位の分布(1 位から) |")
    P("|---|---|---|---|---|---|---|")
    rrows = []
    for gname, g in [("2001-2010", lambda y: y <= 2010), ("2015-2025", lambda y: y >= 2015), ("all", lambda y: True)]:
        by = collections.defaultdict(list)
        for y in years:
            if g(y):
                for a in info[y]["A"]:
                    by[a["pos"]].append(a)
        for k in sorted(by):
            L = by[k]
            dist = collections.Counter(math.ceil(a["rank"]) for a in L)
            mr = sum(a["rank"] for a in L) / len(L)
            mn = sum(a["nrank"] for a in L) / len(L)
            mz = sum(a["z"] for a in L) / len(L)
            rrows.append(dict(group=gname, position=k, acts=len(L), mean_rank=f"{float(mr):.3f}", mean_norm_rank=f"{float(mn):.3f}",
                              mean_z=f"{mz:.3f}", rank_counts=";".join(f"{r}:{dist[r]}" for r in sorted(dist))))
            P(f"| {gname} | {k} | {len(L)} | {float(mr):.2f} | {float(mn):.3f} | {mz:.3f} | " + " ".join(f"{r}:{dist[r]}" for r in sorted(dist)) + " |")
    write(os.path.join(o, "order_rank_by_position.csv"), rrows)
    P("\n順位は同点のとき平均(2017 年 4 位、2020 年 5 位など)。順位の分布は切り上げた順位で数える。z は年内の合計点の標準化(母集団の標準偏差)。\n")

    # permutation (descriptive, overlaps T1 of section 8.5)
    def stats(perm_pos):
        cs, fs = [], []
        for y in years:
            A = info[y]["A"]
            pos = perm_pos[y]
            cs.append(pearson([pos[a["act"]] for a in A], [float(a["rank"]) for a in A]))
            fs.append(float(next(a["nrank"] for a in A if pos[a["act"]] == 1)))
        return sum(cs) / len(cs), sum(fs) / len(fs)
    obs_pos = {y: {a["act"]: a["pos"] for a in info[y]["A"]} for y in years}
    c0, f0 = stats(obs_pos)
    rng = random.Random(SEED)
    cs, fs = [], []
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
        c, f_ = stats(pp)
        cs.append(c)
        fs.append(f_)
    mc, mf = sum(cs) / nperm, sum(fs) / nperm
    pc = (1 + sum(abs(c - mc) >= abs(c0 - mc) - 1e-12 for c in cs)) / (nperm + 1)
    pf = (1 + sum(abs(f_ - mf) >= abs(f0 - mf) - 1e-12 for f_ in fs)) / (nperm + 1)
    P(f"年内の並べ替え {nperm} 回(seed {SEED}、2002〜2016 年の敗者復活組は最後に固定):")
    P(f"- 出番と順位の相関(年ごとの Pearson の 21 年平均): 観測 {c0:.4f}、並べ替えの平均 {mc:.4f}、両側 p = {pc:.4f}(負は遅いほど上位)")
    P(f"- 出番 1 の組の正規化順位の 21 年平均: 観測 {f0:.4f}、並べ替えの平均 {mf:.4f}、両側 p = {pf:.4f}")
    P("- これは §8.5 の事前に決めた検定 T1(出番と点)と同じ仮説の別の指標で、新しい検定として数えない。21 大会では検出力が低い。\n")

    # ---- 3. same act across years
    P("## 3. 同じ組の複数回の出場\n")
    byact = collections.defaultdict(list)
    for y in years:
        for a in info[y]["A"]:
            byact[a["act"]].append((y, a))
    reprows = []
    xs, ys_ = [], []
    xs_d, ys_d = [], []
    for act, L in byact.items():
        if len(L) < 2:
            continue
        L_ = [(y, a) for y, a in L if not a["fixed"]]
        for y, a in L:
            reprows.append(dict(act=act, year=y, n=info[y]["n"], position=a["pos"],
                                norm_position=f"{(a['pos'] - 1) / (info[y]['n'] - 1):.4f}",
                                rank=f"{float(a['rank']):g}", norm_rank=f"{float(a['nrank']):.4f}", z=f"{a['z']:.4f}",
                                finalist=int(a["finalist"]), revival_fixed_last=int(a["fixed"]), appearances=len(L)))
        for subset, X, Y in ((L, xs, ys_), (L_, xs_d, ys_d)):
            if len(subset) < 2:
                continue
            npos = [(a["pos"] - 1) / (info[y]["n"] - 1) for y, a in subset]
            nr = [float(a["nrank"]) for y, a in subset]
            mp, mr = sum(npos) / len(npos), sum(nr) / len(nr)
            X += [v - mp for v in npos]
            Y += [v - mr for v in nr]
    write(os.path.join(o, "order_act_repeat.csv"), reprows)
    nact = len({r["act"] for r in reprows})
    P(f"2 回以上出場した組 {nact}、その出場 {len(reprows)}。組ごとに平均を引いた正規化出番と正規化順位(0 = 1 位):")
    P(f"- 全出場: 点の数 {len(xs)}、相関 {pearson(xs, ys_):.3f}、傾き {slope(xs, ys_):.3f}(出番が 0 から 1 へ動いたときの正規化順位の変化)")
    P(f"- 固定位置の敗者復活の出場を除く: 点の数 {len(xs_d)}、相関 {pearson(xs_d, ys_d):.3f}、傾き {slope(xs_d, ys_d):.3f}")
    P("- 組の水準(固定効果)は引いてあるが、年ごとの他の出場組や組の成長は引いていない。記述のみ。\n")

    # ---- 5. reaction trace and panel spread
    P("## 5. 直前の組での他の審査員とのずれと、次の組の点\n")
    rec = []  # (year, judge, k, y, x_panel, x_own)
    for y in years:
        A = info[y]["A"]
        J = [j for j in S[y] if not j.startswith("一般:")]
        seq = [a["act"] for a in A]
        for j in J:
            sc = [S[y][j][a] for a in seq]
            for k in range(2, len(seq)):  # 0-based index k = position k+1 >= 3
                prev_mean = Fr(sum(sc[:k]), k)
                yy = float(sc[k] - prev_mean)
                others = [S[y][i][seq[k - 1]] for i in J if i != j]
                xp = float(sc[k - 1] - Fr(sum(others), len(others)))
                xo = float(sc[k - 1] - Fr(sum(sc[:k - 1]), k - 1))
                others_k = [S[y][i][seq[k]] for i in J if i != j]
                y2 = float(sc[k] - Fr(sum(others_k), len(others_k)))
                others_2 = [S[y][i][seq[k - 2]] for i in J if i != j]
                x2 = float(sc[k - 2] - Fr(sum(others_2), len(others_2)))
                rec.append((y, j, k + 1, yy, xp, xo, y2, x2))
    write(os.path.join(o, "order_reaction.csv"),
          [dict(year=y, judge=j, position=k, dev_from_own_prior_mean=f"{yy:.4f}",
                prev_dev_from_others_mean=f"{xp:.4f}", prev_dev_from_own_earlier_mean=f"{xo:.4f}", dev_from_others_mean=f"{y2:.4f}") for y, j, k, yy, xp, xo, y2, x2 in rec])
    P("y = 出番 k の自分の点 − 出番 1..k−1 の自分の平均。x = 出番 k−1 の自分の点 − 他の審査員の平均(出番 k−1)。"
      "x_own = 出番 k−1 の自分の点 − 出番 1..k−2 の自分の平均。k ≥ 3。2001 年の一般審査員は除く。\n")
    rng = random.Random(SEED + 1)
    for gname, g in [("all", lambda y: True), ("2001-2010", lambda y: y <= 2010), ("2015-2025", lambda y: y >= 2015)]:
        R = [r for r in rec if g(r[0])]
        b = slope([r[4] for r in R], [r[3] for r in R])
        b1, b2 = ols2([r[4] for r in R], [r[5] for r in R], [r[3] for r in R])
        # baseline: within year, give each judge the x-series of another judge (random derangement)
        idx = collections.defaultdict(dict)
        for r in R:
            idx[(r[0], r[1])][r[2]] = r
        base, base2, base3 = [], [], []
        b3 = slope([r[4] for r in R], [r[6] for r in R])
        for _ in range(2000):
            X, Y, XO, Y2 = [], [], [], []
            for y in sorted({r[0] for r in R}):
                J = sorted({r[1] for r in R if r[0] == y})
                while True:
                    perm = J[:]
                    rng.shuffle(perm)
                    if all(a != b_ for a, b_ in zip(J, perm)):
                        break
                for j, jj in zip(J, perm):
                    for k, r in idx[(y, j)].items():
                        X.append(idx[(y, jj)][k][4])
                        XO.append(r[5])
                        Y.append(r[3])
                        Y2.append(r[6])
            base.append(slope(X, Y))
            base2.append(ols2(X, XO, Y)[0])
            base3.append(slope(X, Y2))
        base.sort()
        base2.sort()
        base3.sort()
        P(f"- {gname}(セル {len(R)}): y の x への傾き {b:.3f}。審査員の対応を崩した基準(年内で他の審査員の x を割り当てる、2,000 回): "
          f"中央値 {base[1000]:.3f}、2.5〜97.5% {base[50]:.3f}〜{base[1949]:.3f}")
        P(f"  x と x_own の 2 変数: x の係数 {b1:.3f}、x_own の係数 {b2:.3f}。基準での x の係数: 中央値 {base2[1000]:.3f}、2.5〜97.5% {base2[50]:.3f}〜{base2[1949]:.3f}")
        P(f"  y2 の、2 つ前(出番 k−2)の他の審査員とのずれへの傾き {slope([r[7] for r in R], [r[6] for r in R]):.3f}。"
          f"y2 を x と 2 つ前のずれの 2 変数で: 係数 " + " / ".join(f"{v:.3f}" for v in ols2([r[4] for r in R], [r[7] for r in R], [r[6] for r in R])))
        P(f"  y2(出番 k の自分の点 − 他の審査員の平均)の x への傾き {b3:.3f}。基準: 中央値 {base3[1000]:.3f}、2.5〜97.5% {base3[50]:.3f}〜{base3[1949]:.3f}")
    P("\n記述のみ。y と x は同じ審査員の点を含むので、平均への回帰があれば x の傾きは基準より負に寄る。x_own を入れた係数も、他人の点への反応と回帰を完全には分けない。\n")

    P("### 組ごとの審査員間の標準偏差と出番\n")
    sdrows = []
    for y in years:
        A = info[y]["A"]
        J = [j for j in S[y] if not j.startswith("一般:")]
        for a in A:
            v = [S[y][j][a["act"]] for j in J]
            m = Fr(sum(v), len(v))
            sd = math.sqrt(float(sum((x - m) ** 2 for x in v) / len(v)))
            sdrows.append(dict(year=y, position=a["pos"], act=a["act"], judges=len(J), panel_sd=f"{sd:.4f}",
                               panel_range=max(v) - min(v), revival_fixed_last=int(a["fixed"])))
    write(os.path.join(o, "order_panel_sd.csv"), sdrows)
    P("| 範囲 | 出番ごとの審査員間標準偏差の平均(出番 1, 2, …) | 年ごとの相関(出番, 標準偏差)の平均 |")
    P("|---|---|---|")
    for gname, g in [("2001-2010", lambda y: y <= 2010), ("2015-2025", lambda y: y >= 2015), ("all", lambda y: True)]:
        by = collections.defaultdict(list)
        cors = []
        for y in years:
            if not g(y):
                continue
            R = [r for r in sdrows if r["year"] == y]
            for r in R:
                by[r["position"]].append(float(r["panel_sd"]))
            cors.append(pearson([r["position"] for r in R], [float(r["panel_sd"]) for r in R]))
        P(f"| {gname} | " + ", ".join(f"{sum(by[k]) / len(by[k]):.2f}" for k in sorted(by)) + f" | {sum(cors) / len(cors):.3f}({len(cors)} 年) |")
    P("\n2002〜2016 年の最後の出番は敗者復活組。標準偏差は母集団の式。")
    with open(os.path.join(o, "order_summary.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
