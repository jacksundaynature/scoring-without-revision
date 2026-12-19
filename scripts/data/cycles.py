"""Pairwise majorities from the first-round scores: cycles among three acts.  Descriptive / exploratory.

Usage: python3 -I scripts/cycles.py data out
Pairwise comparison of acts x, y: the number of voters scoring x higher against the number scoring y higher;
a voter with equal scores abstains; equal counts = a draw.  Voters are the columns of the first-round table
(as in out/condorcet.csv: in 2001 the 7 judges and the 3 audience venues; the 7 judges alone are a variant).
A triple is a *strict cycle* if x>y>z>x with all three majorities strict.  It is a *cycle with draws* if it is
not a strict cycle but the weak relation (x R y iff x is not beaten by y) is intransitive on the triple.
Official order: published total, then the judge-majority between two acts; acts still level share a place
(two such pairs exist; they are kept in input order only where an order is needed, and flagged).
Public outputs contain no names: out/cycles_year.csv, out/cycles_spread.csv, out/cycles_k.csv,
out/cycles_final.csv, out/cycles_summary.md.
"""
import collections
import csv
import itertools
import os
import sys
from fractions import Fraction as Fr
from math import comb


def load(d):
    acts = collections.defaultdict(list)
    with open(os.path.join(d, "m1_acts.csv"), encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            acts[int(r["year"])].append(dict(act=r["act"], pos=int(r["order"]), total=int(r["total_published"]),
                                             finalist=r["finalist"] == "1", winner=r["placing"] == "優勝"))
    S = collections.defaultdict(lambda: collections.defaultdict(dict))
    with open(os.path.join(d, "m1_scores.csv"), encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            S[int(r["year"])][r["judge"]][r["act"]] = int(r["score"])
    return acts, S


def margin(Sy, voters, x, y):
    return sum(Sy[v][x] > Sy[v][y] for v in voters) - sum(Sy[v][x] < Sy[v][y] for v in voters)


def classify(M, a, b, c):
    """M[(x,y)] = margin.  Returns 'strict', 'draw', or None."""
    t = (a, b, c)
    s = [M[(t[i], t[(i + 1) % 3])] for i in range(3)]
    if all(v > 0 for v in s) or all(v < 0 for v in s):
        return "strict"
    R = lambda x, y: M[(x, y)] >= 0
    for x, y, z in itertools.permutations(t):
        if R(x, y) and R(y, z) and not R(x, z):
            return "draw"
    return None


def pair_matrix(Sy, voters, names):
    M = {}
    for x in names:
        for y in names:
            if x != y:
                M[(x, y)] = margin(Sy, voters, x, y)
    return M


def write(path, rows):
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def main():
    d, o = sys.argv[1], sys.argv[2]
    acts, S = load(d)
    years = sorted(acts)
    out = []
    P = out.append
    P("# 対比較の多数決と三すくみ(cycles.py の出力から自動生成)\n")
    P("投票者 = ファーストラウンドの表の列(2001 年は審査員 7 + 一般 3 会場。out/condorcet.csv と同じ)。点が同じ投票者は棄権、人数が同じなら引き分け。\n")
    yrows, sprows, frows = [], [], []
    spread_bins = [("≤1", 0, 1), ("(1,2]", 1, 2), ("(2,4]", 2, 4), ("(4,8]", 4, 8), (">8", 8, 10 ** 9)]
    spread_cnt = collections.defaultdict(lambda: [0, 0, 0])
    unresolved = []
    for y in years:
        A = acts[y]
        names = [a["act"] for a in A]
        voters = list(S[y])
        judges = [v for v in voters if not v.startswith("一般:")]
        M = pair_matrix(S[y], voters, names)
        tot = {a["act"]: a["total"] for a in A}

        def better(x, z):
            if tot[x] != tot[z]:
                return tot[x] > tot[z]
            return sum(S[y][j][x] > S[y][j][z] for j in judges) > sum(S[y][j][x] < S[y][j][z] for j in judges)
        R = sorted(names, key=lambda a: sum(better(b, a) for b in names))
        for i in range(len(R) - 1):
            if not better(R[i], R[i + 1]):
                unresolved.append((y, i + 1))
        place = {a: i + 1 for i, a in enumerate(R)}
        n = len(names)
        nc = len(voters)
        cw = [x for x in names if all(M[(x, z)] > 0 for z in names if z != x)]
        wcw = [x for x in names if all(M[(x, z)] >= 0 for z in names if z != x)]
        strict = draw = 0
        for t in itertools.combinations(names, 3):
            c = classify(M, *t)
            strict += c == "strict"
            draw += c == "draw"
            spread = Fr(max(tot[a] for a in t) - min(tot[a] for a in t), nc)
            for bname, lo, hi in spread_bins:
                if lo < spread <= hi or (bname == "≤1" and spread <= 1):
                    spread_cnt[bname][0] += 1
                    spread_cnt[bname][1] += c == "strict"
                    spread_cnt[bname][2] += c == "draw"
                    break

        def sub(k):
            T = R[:k]
            st = sum(classify(M, *t) == "strict" for t in itertools.combinations(T, 3))
            dr = sum(classify(M, *t) == "draw" for t in itertools.combinations(T, 3))
            c_ = [x for x in T if all(M[(x, z)] > 0 for z in T if z != x)]
            return st, dr, (place[c_[0]] if c_ else "")
        s3, d3, c3 = sub(3)
        s5, d5, c5 = sub(5)
        # variant: top five plus every act not separated from the 5th place by the official rule
        T5t = [x for x in R if place[x] <= 5 or not better(R[4], x)]
        s5t = sum(classify(M, *t) == "strict" for t in itertools.combinations(T5t, 3))
        d5t = sum(classify(M, *t) == "draw" for t in itertools.combinations(T5t, 3))
        alldraw = sum(all(M[(t[i], t[j])] == 0 for i in range(3) for j in range(3) if i != j) for t in itertools.combinations(names, 3))
        # pairs where the total order and the majority disagree
        contra = drawpairs = 0
        for i in range(n):
            for k in range(i + 1, n):
                x, z = R[i], R[k]
                if M[(x, z)] < 0:
                    contra += 1
                elif M[(x, z)] == 0:
                    drawpairs += 1
        yrows.append(dict(year=y, acts=n, voters=nc, triples=comb(n, 3), strict_cycles=strict, cycles_with_draws=draw,
                          condorcet_winner_place=place[cw[0]] if cw else "", weak_condorcet_winner_places=";".join(str(place[x]) for x in wcw),
                          top3_strict=s3, top3_draw=d3, top3_condorcet_place=c3, top5_strict=s5, top5_draw=d5, top5_condorcet_place=c5,
                          top5_with_ties_n=len(T5t), top5_with_ties_strict=s5t, top5_with_ties_draw=d5t, all_draw_triples=alldraw,
                          pairs=comb(n, 2), pairs_total_vs_majority_reversed=contra, pairs_majority_draw=drawpairs))
    write(os.path.join(o, "cycles_year.csv"), yrows)
    P(f"合計点でも審査員の多数でも決まらない隣接の順位(公式に同順位、(年, i) は i 位と i+1 位の対): {unresolved}。"
      "全組の三すくみの数には影響しない。上位 5 組はこの並び(同順位の中は入力順)の先頭 5 組。5 位と同順位の組をすべて含める変形も出力する。\n")

    P("## 1. 全組での三すくみ\n")
    P("| 年 | 組 | 投票者 | 3 組の組み合わせ | 厳密な循環 | 引き分けを含む循環 | Condorcet 勝者(合計点の順位) | 弱い Condorcet 勝者 | 上位 3 組: 厳密/引き分け | 上位 5 組: 厳密/引き分け | 合計の順と多数決が逆の対 | 多数決が引き分けの対 |")
    P("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for r in yrows:
        P(f"| {r['year']} | {r['acts']} | {r['voters']} | {r['triples']} | {r['strict_cycles']} | {r['cycles_with_draws']} | {r['condorcet_winner_place'] or '—'} | "
          f"{r['weak_condorcet_winner_places'] or '—'} | {r['top3_strict']}/{r['top3_draw']} | {r['top5_strict']}/{r['top5_draw']} | {r['pairs_total_vs_majority_reversed']} | {r['pairs_majority_draw']} |")
    T = sum(r["triples"] for r in yrows)
    P(f"\n合計: 3 組の組み合わせ {T}、厳密な循環 {sum(r['strict_cycles'] for r in yrows)}、引き分けを含む循環 {sum(r['cycles_with_draws'] for r in yrows)}。"
      f"厳密な循環がある大会 {sum(r['strict_cycles'] > 0 for r in yrows)}/21、どちらかの循環がある大会 {sum(r['strict_cycles'] + r['cycles_with_draws'] > 0 for r in yrows)}/21。")
    P(f"Condorcet 勝者がいる大会 {sum(r['condorcet_winner_place'] != '' for r in yrows)}/21、そのうち合計点 1 位 {sum(r['condorcet_winner_place'] == 1 for r in yrows)}。")
    P(f"上位 3 組に循環: 厳密 {sum(r['top3_strict'] for r in yrows)}、引き分けを含む {sum(r['top3_draw'] for r in yrows)}。上位 5 組の中の循環: 厳密 {sum(r['top5_strict'] for r in yrows)}(大会 {sum(r['top5_strict'] > 0 for r in yrows)})、引き分けを含む {sum(r['top5_draw'] for r in yrows)}(大会 {sum(r['top5_draw'] > 0 for r in yrows)})。")
    P("5 位と同順位の組を含める変形: " + ", ".join(f"{r['year']}: {r['top5_with_ties_n']} 組、厳密 {r['top5_with_ties_strict']}、引き分けを含む {r['top5_with_ties_draw']}" for r in yrows if r["top5_with_ties_n"] > 5)
      + f"。全体で厳密 {sum(r['top5_with_ties_strict'] for r in yrows)}、引き分けを含む {sum(r['top5_with_ties_draw'] for r in yrows)}。")
    P("上位 5 組の引き分けを含む循環がある大会: " + ", ".join(str(r["year"]) for r in yrows if r["top5_draw"]) + "。5 位と同順位の組を含めた場合: " + ", ".join(str(r["year"]) for r in yrows if r["top5_with_ties_draw"]))
    P(f"3 対とも引き分けの組み合わせ(循環に数えない): {sum(r['all_draw_triples'] for r in yrows)}")
    P(f"合計点の順と多数決が逆の対: {sum(r['pairs_total_vs_majority_reversed'] for r in yrows)}/{sum(r['pairs'] for r in yrows)} 対(大会 {sum(r['pairs_total_vs_majority_reversed'] > 0 for r in yrows)})、多数決が引き分けの対 {sum(r['pairs_majority_draw'] for r in yrows)}。\n")
    P("### 3 組の合計点の幅(1 列あたり)ごとの循環\n")
    P("| 幅 | 3 組の組み合わせ | 厳密な循環 | 引き分けを含む循環 | 割合(どちらか) |")
    P("|---|---|---|---|---|")
    for bname, _, _ in spread_bins:
        c = spread_cnt[bname]
        sprows.append(dict(spread_per_column=bname, triples=c[0], strict=c[1], with_draws=c[2]))
        P(f"| {bname} | {c[0]} | {c[1]} | {c[2]} | {(c[1] + c[2]) / c[0]:.3f} |" if c[0] else f"| {bname} | 0 | 0 | 0 | — |")
    write(os.path.join(o, "cycles_spread.csv"), sprows)

    # ---- 2. number of voters
    P("\n## 2. 審査員の人数 k と三すくみ(審査員だけ。2001 年は審査員 7 名)\n")
    P("各大会で審査員から k 人の部分集合をすべて取り、全組の 3 組の組み合わせのうち循環になる割合を部分集合で平均。\n")
    krows = []
    P("| k | 大会 | 部分集合の総数 | 厳密な循環の割合 | 引き分けを含む循環の割合 |")
    P("|---|---|---|---|---|")
    for k in (3, 5, 7, 9):
        nsub = 0
        st_sum = dr_sum = 0.0
        ny = 0
        for y in years:
            judges = [v for v in S[y] if not v.startswith("一般:")]
            if len(judges) < k:
                continue
            ny += 1
            names = [a["act"] for a in acts[y]]
            trip = list(itertools.combinations(names, 3))
            subs = list(itertools.combinations(judges, k))
            st_y = dr_y = 0.0
            for sb in subs:
                M = pair_matrix(S[y], sb, names)
                st = dr = 0
                for t in trip:
                    c = classify(M, *t)
                    st += c == "strict"
                    dr += c == "draw"
                st_y += st / len(trip)
                dr_y += dr / len(trip)
            st_sum += st_y / len(subs)
            dr_sum += dr_y / len(subs)
            nsub += len(subs)
        krows.append(dict(k=k, contests=ny, subsets=nsub, strict_share=f"{st_sum / ny:.4f}", draw_share=f"{dr_sum / ny:.4f}"))
        P(f"| {k} | {ny} | {nsub} | {st_sum / ny:.4f} | {dr_sum / ny:.4f} |")
    write(os.path.join(o, "cycles_k.csv"), krows)
    P("\n大会ごとの割合は大会を等しく重みづけ。k = 9 は審査員 9 名の 3 大会だけ。")
    P("\n審査員数ごと(全員、2001 は審査員 7 名のみ):")
    byJ = collections.defaultdict(list)
    for y in years:
        judges = [v for v in S[y] if not v.startswith("一般:")]
        names = [a["act"] for a in acts[y]]
        M = pair_matrix(S[y], judges, names)
        trip = list(itertools.combinations(names, 3))
        st = sum(classify(M, *t) == "strict" for t in trip)
        dr = sum(classify(M, *t) == "draw" for t in trip)
        byJ[len(judges)].append((y, st, dr, len(trip)))
    for J_, L in sorted(byJ.items()):
        P(f"- 審査員 {J_} 名: {len(L)} 大会、厳密 {sum(x[1] for x in L)}/{sum(x[3] for x in L)}、引き分けを含む {sum(x[2] for x in L)}/{sum(x[3] for x in L)}")

    # ---- 3. finalists
    P("\n## 3. 最終決戦の 3 組(2002〜2025)\n")
    P("対比較はファーストラウンドの点から作る。最終決戦の票は 1 人 1 票なので、票から対比較は復元できない。\n")
    for y in years:
        if y == 2001:
            continue
        A = acts[y]
        voters = list(S[y])
        judges = [v for v in voters if not v.startswith("一般:")]
        tot = {a["act"]: a["total"] for a in A}

        def better(x, z):
            if tot[x] != tot[z]:
                return tot[x] > tot[z]
            return sum(S[y][j][x] > S[y][j][z] for j in judges) > sum(S[y][j][x] < S[y][j][z] for j in judges)
        Fa = [a for a in A if a["finalist"]]
        F = sorted(Fa, key=lambda a: sum(better(b["act"], a["act"]) for b in Fa))
        for i in range(2):
            assert better(F[i]["act"], F[i + 1]["act"]), (y, "unresolved place among finalists")
        names = [a["act"] for a in F]
        M = pair_matrix(S[y], voters, names)
        cw = [x for x in names if all(M[(x, z)] > 0 for z in names if z != x)]
        cyc = classify(M, *names)
        first = names[0]  # official first place (resolved in every year, asserted above)
        win = [a["act"] for a in F if a["winner"]][0]
        frows.append(dict(year=y, condorcet_among_finalists_place=(names.index(cw[0]) + 1) if cw else "",
                          cycle=cyc or "", total_first_place=1, final_winner_place=names.index(win) + 1,
                          all_three_agree=int(bool(cw) and cw[0] == first == win),
                          condorcet_ne_total_first=int(bool(cw) and cw[0] != first),
                          winner_eq_condorcet=int(bool(cw) and cw[0] == win), winner_eq_total_first=int(win == first),
                          totals_distinct=int(len({a['total'] for a in F}) == 3)))
    write(os.path.join(o, "cycles_final.csv"), frows)
    P("| 年 | 3 組の中の Condorcet 勝者(合計の順位) | 循環 | 最終決戦の優勝(合計の順位) |")
    P("|---|---|---|---|")
    for r in frows:
        P(f"| {r['year']} | {r['condorcet_among_finalists_place'] or '—'} | {r['cycle'] or 'なし'} | {r['final_winner_place']} |")
    nf = len(frows)
    P(f"\n20 大会: 3 組の中に Condorcet 勝者 {sum(r['condorcet_among_finalists_place'] != '' for r in frows)}、循環 厳密 {sum(r['cycle'] == 'strict' for r in frows)}・引き分けを含む {sum(r['cycle'] == 'draw' for r in frows)}。"
      f"Condorcet 勝者 ≠ 合計 1 位 {sum(r['condorcet_ne_total_first'] for r in frows)}。3 つ(Condorcet 勝者・合計 1 位・優勝)が一致 {sum(r['all_three_agree'] for r in frows)}。"
      f"優勝 = Condorcet 勝者 {sum(r['winner_eq_condorcet'] for r in frows)}、優勝 = 合計 1 位 {sum(r['winner_eq_total_first'] for r in frows)}。"
      f"3 組の合計点がすべて異なる大会 {sum(r['totals_distinct'] for r in frows)}/{nf}。")
    # 2001 variant: judges only
    y = 2001
    judges = [v for v in S[y] if not v.startswith("一般:")]
    names = [a["act"] for a in acts[y]]
    M = pair_matrix(S[y], judges, names)
    trip = list(itertools.combinations(names, 3))
    P(f"\n変種: 2001 年を審査員 7 名だけで: 厳密な循環 {sum(classify(M, *t) == 'strict' for t in trip)}、引き分けを含む {sum(classify(M, *t) == 'draw' for t in trip)}(全 {len(trip)})")
    with open(os.path.join(o, "cycles_summary.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
