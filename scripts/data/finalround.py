"""Final round (2 acts in 2001, 3 acts from 2002) against the first round.  Descriptive / exploratory.

Usage: python3 -I scripts/finalround.py data out [n_perm]
First-round places: official rule (published total; on equal totals the number of judges who scored one
act above the other).  Places that remain tied after both steps are reported as unresolved.
Final round: one vote per judge (data/m1_final.csv); the winner is data/m1_acts.csv placing == 優勝
(on equal votes the better first-round place wins, data/rules.md).  Per-judge comparisons use only the
judges (2001: the 7 judges; the audience venues did not vote in the final).
Public outputs contain aggregates only (no judge or act names): out/final_year.csv, out/final_by_place.csv,
out/final_summary.md.  A per-judge table with names is written to work/final_judge_votes.csv (not public).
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
                                             revival=r["revival"] == "1", finalist=r["finalist"] == "1",
                                             winner=r["placing"] == "優勝"))
    S = collections.defaultdict(lambda: collections.defaultdict(dict))
    with open(os.path.join(d, "m1_scores.csv"), encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if r["judge"].startswith("一般:"):
                continue
            S[int(r["year"])][r["judge"]][r["act"]] = int(r["score"])
    V = collections.defaultdict(lambda: collections.defaultdict(dict))
    forder = collections.defaultdict(dict)
    with open(os.path.join(d, "m1_final.csv"), encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            y = int(r["year"])
            V[y][r["judge"]][r["act"]] = int(r["vote"])
            forder[y][r["act"]] = int(r["final_order"])
    return acts, S, V, forder


def kendall_w(rank_rows):
    # rank_rows: list over judges of dict act->rank (ties averaged).  W with the usual tie correction.
    m = len(rank_rows)
    items = list(rank_rows[0])
    n = len(items)
    R = {a: sum(r[a] for r in rank_rows) for a in items}
    Rbar = Fr(m * (n + 1), 2)
    Ssum = sum((R[a] - Rbar) ** 2 for a in items)
    T = 0
    for r in rank_rows:
        for c in collections.Counter(r.values()).values():
            T += c ** 3 - c
    den = Fr(m * m * (n ** 3 - n), 12) - Fr(m * T, 12)
    return Ssum / den if den else None


def avg_ranks(scores):
    # higher score = rank 1; ties averaged
    items = sorted(scores, key=lambda a: -scores[a])
    out = {}
    i = 0
    while i < len(items):
        k = i
        while k + 1 < len(items) and scores[items[k + 1]] == scores[items[i]]:
            k += 1
        for t in range(i, k + 1):
            out[items[t]] = Fr(i + k + 2, 2)
        i = k + 1
    return out


def spearman(x, y):
    def rk(v):
        idx = sorted(range(len(v)), key=lambda i: v[i])
        r = [0.0] * len(v)
        i = 0
        while i < len(idx):
            k = i
            while k + 1 < len(idx) and v[idx[k + 1]] == v[idx[i]]:
                k += 1
            for t in range(i, k + 1):
                r[idx[t]] = (i + k) / 2 + 1
            i = k + 1
        return r
    a, b = rk(x), rk(y)
    n = len(a)
    ma, mb = sum(a) / n, sum(b) / n
    sab = sum((p - ma) * (q - mb) for p, q in zip(a, b))
    saa = sum((p - ma) ** 2 for p in a)
    sbb = sum((q - mb) ** 2 for q in b)
    return sab / math.sqrt(saa * sbb) if saa and sbb else float("nan")


def write(path, rows):
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def main():
    d, o = sys.argv[1], sys.argv[2]
    nperm = int(sys.argv[3]) if len(sys.argv) > 3 else 20000
    acts, S, V, forder = load(d)
    years = sorted(acts)
    out = []
    P = out.append
    P("# 最終決戦とファーストラウンド(finalround.py の出力から自動生成)\n")
    first_seen = {}
    for y in years:
        for a in acts[y]:
            first_seen.setdefault(a["act"], y)
    first_final = {}  # first year in these data in which the act reached the last round (final round)
    for y in years:
        for a in acts[y]:
            if a["finalist"]:
                first_final.setdefault(a["act"], y)
    yrows = []
    jrows = []
    unresolved_top = []
    for y in years:
        A = acts[y]
        J = list(S[y])
        ncol = len(J) + (3 if y == 2001 else 0)

        def better(x, z):
            if x["total"] != z["total"]:
                return x["total"] > z["total"]
            return sum(S[y][j][x["act"]] > S[y][j][z["act"]] for j in J) > sum(S[y][j][x["act"]] < S[y][j][z["act"]] for j in J)
        R = sorted(A, key=lambda a: sum(better(b, a) for b in A))
        k = 2 if y == 2001 else 3
        F = R[:k]
        assert {a["act"] for a in F} == {a["act"] for a in A if a["finalist"]}
        for i in range(k - 1):
            if not better(F[i], F[i + 1]):
                unresolved_top.append((y, i + 1))
        win = [a for a in A if a["winner"]]
        assert len(win) == 1 and win[0] in F
        w = win[0]
        place = {a["act"]: i + 1 for i, a in enumerate(F)}
        votes = {a["act"]: sum(V[y][j].get(a["act"], 0) for j in V[y]) for a in F}
        nv = len(V[y])
        assert sum(votes.values()) == nv, y
        top = max(votes.values())
        assert votes[w["act"]] == top
        tied_top = sum(1 for v in votes.values() if v == top) > 1
        sv = sorted(votes.values(), reverse=True)
        # judges' own first-round order of the finalists
        own_top_strict = own_top_is1 = vote_own_top = vote_own_top_n = 0
        unif = Fr(0)  # expected count of own-top votes if each voting judge chose uniformly among the finalists
        tie_cases = []
        rank_rows = []
        for j in J:
            sc = {a["act"]: S[y][j][a["act"]] for a in F}
            rank_rows.append(avg_ranks(sc))
            mx = max(sc.values())
            tops = [a for a, s in sc.items() if s == mx]
            if len(tops) == 1:
                own_top_strict += 1
                own_top_is1 += tops[0] == F[0]["act"]
            vote = [a for a, v in V[y][j].items() if v == 1] if j in V[y] else []
            if j in V[y]:
                assert len(vote) == 1, (y, j)
                vt = vote[0]
                if len(tops) == 1:
                    vote_own_top_n += 1
                    vote_own_top += vt == tops[0]
                    unif += Fr(1, k)
                else:
                    tie_cases.append(("tied top: vote to one of tied tops" if vt in tops else "tied top: vote elsewhere",
                                      "to better first-round place among tied" if vt in tops and place[vt] == min(place[t] for t in tops) else ""))
                jrows.append(dict(year=y, judge=j, own_scores=";".join(str(sc[a["act"]]) for a in F),
                                  vote_place=place[vt], own_top_places=";".join(str(place[t]) for t in tops)))
        Wk = kendall_w(rank_rows)
        sds = []
        for a in F:
            v = [S[y][j][a["act"]] for j in J]
            m = sum(v) / len(v)
            sds.append(math.sqrt(sum((x - m) ** 2 for x in v) / len(v)))
        tot = {a["act"]: a["total"] for a in F}
        yrows.append(dict(
            year=y, finalists=k, judges_voting=nv, score_columns=ncol,
            winner_first_round_place=place[w["act"]], votes_by_place=";".join(str(votes[a["act"]]) for a in F),
            winner_votes=votes[w["act"]], margin_votes=sv[0] - sv[1], unanimous=int(sv[0] == nv), tie_on_votes=int(tied_top),
            g12=F[0]["total"] - F[1]["total"], g13=F[0]["total"] - F[-1]["total"],
            g12_per_column=f"{(F[0]['total'] - F[1]['total']) / ncol:.3f}", g13_per_column=f"{(F[0]['total'] - F[-1]['total']) / ncol:.3f}",
            first_place_vote_share=f"{votes[F[0]['act']] / nv:.4f}",
            share_judges_own_top_is_first_place=f"{own_top_is1}/{len(J)}", judges_with_strict_own_top=own_top_strict,
            vote_for_own_strict_top=f"{vote_own_top}/{vote_own_top_n}", uniform_expected_own_top=str(unif), tied_top_judges=len(tie_cases),
            tied_top_vote_to_tied=sum(1 for t in tie_cases if t[0].endswith("tied tops")),
            kendall_W=f"{float(Wk):.4f}" if Wk is not None else "", mean_between_judge_sd=f"{sum(sds) / len(sds):.6f}",
            final_order_by_place=";".join(str(forder[y][a["act"]]) for a in F),
            winner_final_order=forder[y][w["act"]], winner_first_round_position=w["pos"],
            first_round_positions_by_place=";".join(str(a["pos"]) for a in F),
            winner_first_appearance=int(first_seen[w["act"]] == y), first_appearance_by_place=";".join(str(int(first_seen[a["act"]] == y)) for a in F),
            winner_first_final=int(first_final[w["act"]] == y), first_final_by_place=";".join(str(int(first_final[a["act"]] == y)) for a in F),
            winner_revival=int(w["revival"]), revival_by_place=";".join(str(int(a["revival"])) for a in F),
        ))
    write(os.path.join(o, "final_year.csv"), yrows)
    os.makedirs(os.path.join(os.path.dirname(os.path.abspath(o)), "work"), exist_ok=True)
    write(os.path.join(os.path.dirname(os.path.abspath(o)), "work", "final_judge_votes.csv"), jrows)

    # ---- (1) place and winning
    P("## 1. ファーストラウンドの順位と優勝\n")
    P(f"ファーストラウンドの最終決戦進出組の中で、合計点でも審査員の多数でも決まらない順位: {unresolved_top if unresolved_top else 'なし'}\n")
    Y3 = [r for r in yrows if r["finalists"] == 3]
    c = collections.Counter(r["winner_first_round_place"] for r in Y3)
    P(f"2002〜2025(3 組、20 大会): 優勝した組のファーストラウンド順位 1 位 {c[1]}、2 位 {c[2]}、3 位 {c[3]}(無作為なら各 20/3 ≈ 6.67)")
    r01 = [r for r in yrows if r["year"] == 2001][0]
    P(f"2001(2 組): 優勝は {r01['winner_first_round_place']} 位通過の組、票 {r01['votes_by_place']}(1 位, 2 位の順)\n")
    P("| ファーストラウンドの順位 | 大会 | 優勝 | 平均得票率 | 得票率の範囲 |")
    P("|---|---|---|---|---|")
    brows = []
    for p in (1, 2, 3):
        sh = [int(r["votes_by_place"].split(";")[p - 1]) / r["judges_voting"] for r in Y3]
        brows.append(dict(place=p, contests=len(Y3), wins=c[p], mean_vote_share=f"{sum(sh) / len(sh):.3f}",
                          min_share=f"{min(sh):.3f}", max_share=f"{max(sh):.3f}"))
        P(f"| {p} | {len(Y3)} | {c[p]} | {sum(sh) / len(sh):.3f} | {min(sh):.3f}〜{max(sh):.3f} |")
    write(os.path.join(o, "final_by_place.csv"), brows)
    # exact binomial tail for >= c[1] wins of 20 with p=1/3 (exploratory)
    n_ = len(Y3)
    tail = sum(Fr(math.comb(n_, k)) * Fr(1, 3) ** k * Fr(2, 3) ** (n_ - k) for k in range(c[1], n_ + 1))
    P(f"\n探索的: 1 位通過の優勝が {c[1]} 回以上になる確率(各大会 1/3 で独立)= {float(tail):.4f}。事前に決めた検定ではない。\n")
    ties = [r for r in yrows if r["tie_on_votes"]]
    P(f"最多票が同数の大会: {len(ties)}(" + ", ".join(f"{r['year']}: 票 {r['votes_by_place']}、優勝 {r['winner_first_round_place']} 位通過" for r in ties) + ")。規則によりファーストラウンドの上位が優勝。")
    # ties on votes below the top: does the recorded final placing follow first-round place?
    low = []
    for y in years:
        F_ = [a for a in acts[y] if a["finalist"] and not a["winner"]]
        if len(F_) == 2:
            vv = {a["act"]: sum(V[y][j].get(a["act"], 0) for j in V[y]) for a in F_}
            if len(set(vv.values())) == 1:
                rec = {a["act"]: a for a in F_}
                with open(os.path.join(d, "m1_acts.csv"), encoding="utf-8") as fh:
                    plc = {r["act"]: r["placing"] for r in csv.DictReader(fh) if int(r["year"]) == y}
                fp = {a["act"]: i + 1 for i, a in enumerate(sorted(acts[y], key=lambda a: -a["total"]))}
                bestfp = min(F_, key=lambda a: fp[a["act"]])
                low.append((y, plc[bestfp["act"]] == "2位"))
    P(f"最下位側の同票(優勝以外の 2 組が同票)の大会: {len(low)}(" + ", ".join(str(y) for y, _ in low) + f")。"
      f"記録された順位がファーストラウンドの上位を 2 位とする: {sum(ok for _, ok in low)}/{len(low)}")
    un = sum(r["unanimous"] for r in yrows)
    P(f"満票: {un}/{len(yrows)}。最多票と次点の差 1 票: {sum(r['margin_votes'] == 1 for r in yrows)}、0 票(同数): {sum(r['margin_votes'] == 0 for r in yrows)}\n")
    # final order
    P("最終決戦の出番(ネタ順)。規則: 2001・2002・2004 再抽選、2003 再抽選、2005〜2019 と 2022〜 は 1 位通過から順に選択、2020・2021 は 3 位→2 位→1 位に固定(data/rules.md)。\n")
    P("| 年 | 選び方 | 出番(1 位, 2 位, 3 位通過の順) | 優勝の出番 | 優勝の順位 |")
    P("|---|---|---|---|---|")
    for r in yrows:
        y = r["year"]
        how = "再抽選" if y in (2001, 2002, 2003, 2004) else ("固定 3→2→1" if y in (2020, 2021) else "1 位から選択")
        P(f"| {y} | {how} | {r['final_order_by_place']} | {r['winner_final_order']} | {r['winner_first_round_place']} |")
    sel = [r for r in Y3 if r["year"] not in (2002, 2003, 2004, 2020, 2021)]
    fo1 = collections.Counter(int(r["final_order_by_place"].split(";")[0]) for r in sel)
    P(f"\n1 位通過が選んだ年({len(sel)} 大会)の 1 位通過の組の出番: " + ", ".join(f"{k} 番目 {fo1[k]}" for k in sorted(fo1)))
    wo = collections.Counter(r["winner_final_order"] for r in Y3)
    P(f"優勝の組の最終決戦の出番(20 大会): " + ", ".join(f"{k} 番目 {wo[k]}" for k in sorted(wo)))
    wo_sel = collections.Counter(r["winner_final_order"] for r in sel)
    P(f"同(1 位通過が選んだ {len(sel)} 大会): " + ", ".join(f"{k} 番目 {wo_sel[k]}" for k in sorted(wo_sel)) + "\n")

    # ---- (2) gaps
    P("## 2. ファーストラウンドの点差と 1 位通過の組の結果\n")
    g = [float(r["g12_per_column"]) for r in Y3]
    s1 = [float(r["first_place_vote_share"]) for r in Y3]
    w1 = [int(r["winner_first_round_place"] == 1) for r in Y3]
    g13 = [float(r["g13_per_column"]) for r in Y3]
    rho = spearman(g, s1)
    rho13 = spearman(g13, s1)
    rng = random.Random(SEED)
    cnt = cnt13 = 0
    for _ in range(nperm):
        sh = s1[:]
        rng.shuffle(sh)
        cnt += abs(spearman(g, sh)) >= abs(rho) - 1e-12
        cnt13 += abs(spearman(g13, sh)) >= abs(rho13) - 1e-12
    P(f"20 大会: 1 位と 2 位の差(1 列あたり)と 1 位通過の組の得票率の Spearman 相関 {rho:.3f}(大会を入れ替える並べ替え {nperm} 回、両側 p = {(cnt + 1) / (nperm + 1):.4f}、探索的)")
    P(f"1 位と 3 位の差(1 列あたり)と得票率: Spearman {rho13:.3f}(同、p = {(cnt13 + 1) / (nperm + 1):.4f}、探索的)\n")
    P("| g12 / 列 | 大会 | 1 位通過の優勝 | 1 位通過の平均得票率 | g12 の値 |")
    P("|---|---|---|---|---|")
    for name, lo, hi in (("≤ 1", -1, 1), ("(1, 2]", 1, 2), ("> 2", 2, 1e9)):
        L = [r for r in Y3 if lo < float(r["g12_per_column"]) <= hi]
        if L:
            P(f"| {name} | {len(L)} | {sum(r['winner_first_round_place'] == 1 for r in L)} | "
              f"{sum(float(r['first_place_vote_share']) for r in L) / len(L):.3f} | " + ", ".join(str(r["g12"]) for r in sorted(L, key=lambda r: r["g12"])) + " |")
    P("")
    P(f"g12 の分布(20 大会): " + ", ".join(str(x) for x in sorted(r["g12"] for r in Y3)) + f"。g13: " + ", ".join(str(x) for x in sorted(r["g13"] for r in Y3)))

    # ---- (3) agreement
    P("\n## 3. 審査員の一致度と最終投票\n")
    tot_strict = sum(r["judges_with_strict_own_top"] for r in yrows)
    vo = [tuple(map(int, r["vote_for_own_strict_top"].split("/"))) for r in yrows]
    P(f"審査員・年 {sum(r['judges_voting'] for r in yrows)}(最終決戦で票を投じた審査員)。ファーストラウンドで最終決戦の組のうち自分の最上位が 1 組に決まる: {tot_strict}、"
      f"そのうち最終投票がその組: {sum(a for a, b in vo)}/{sum(b for a, b in vo)} = {sum(a for a, b in vo) / sum(b for a, b in vo):.3f}")
    ue = sum(Fr(r["uniform_expected_own_top"]) for r in yrows)
    nb = sum(b for a, b in vo)
    P(f"無作為の基準(各審査員が最終決戦の組から等確率に 1 組を選ぶと仮定): 期待される一致 {ue} 件 / {nb} = {float(ue / nb):.6f}"
      f"(2 組の大会の該当 {sum(b for r, (a, b) in zip(yrows, vo) if r['finalists'] == 2)} 件は 1/2)")
    tt = sum(r["tied_top_judges"] for r in yrows)
    tv = sum(r["tied_top_vote_to_tied"] for r in yrows)
    P(f"自分の最上位が同点(2 組以上): {tt} 審査員・年。うち同点の組のどれかに投票 {tv}、それ以外へ {tt - tv}")
    # by place: among judges with strict top, vote kept by place of their top
    jr = []
    with open(os.path.join(os.path.dirname(os.path.abspath(o)), "work", "final_judge_votes.csv"), encoding="utf-8") as fh:
        jr = list(csv.DictReader(fh))
    for p in (1, 2, 3):
        L = [r for r in jr if r["own_top_places"] == str(p)]
        if L:
            P(f"- 自分の最上位が {p} 位通過の組だった審査員・年 {len(L)}: その組に投票 {sum(r['vote_place'] == str(p) for r in L)}")
    tl = [r for r in jr if ";" in r["own_top_places"]]
    if tl:
        lower = sum(1 for r in tl if r["vote_place"] in r["own_top_places"].split(";") and int(r["vote_place"]) == min(map(int, r["own_top_places"].split(";"))))
        P(f"- 同点の最上位のうちファーストラウンドの順位が上の組へ投票: {lower}/{len(tl)}")
    P("")
    P("| 年 | 自分の最上位が 1 位通過の組の審査員 | Kendall の W | 審査員間 SD の平均 | 票(1 位, 2 位, 3 位通過) | 満票 | 最多票と次点の差 |")
    P("|---|---|---|---|---|---|---|")
    for r in yrows:
        P(f"| {r['year']} | {r['share_judges_own_top_is_first_place']} | {r['kendall_W']} | {r['mean_between_judge_sd']} | {r['votes_by_place']} | {r['unanimous']} | {r['margin_votes']} |")
    Wv = [float(r["kendall_W"]) for r in Y3]
    mv = [r["margin_votes"] / r["judges_voting"] for r in Y3]
    P(f"\n20 大会: W と(最多票 − 次点)/票数 の Spearman {spearman(Wv, mv):.3f}; W と 1 位通過の得票率 {spearman(Wv, s1):.3f}; "
      f"審査員間 SD と 1 位通過の得票率 {spearman([float(r['mean_between_judge_sd']) for r in Y3], s1):.3f}(記述)")
    agree = [int(r["share_judges_own_top_is_first_place"].split("/")[0]) / int(r["share_judges_own_top_is_first_place"].split("/")[1]) for r in Y3]
    P(f"自分の最上位が 1 位通過の組だった審査員の割合と 1 位通過の得票率: Spearman {spearman(agree, s1):.3f}(記述)\n")

    # ---- (4) winner vs others
    P("## 4. 優勝組と他の最終決戦進出組\n")
    diffs, pos_w, pos_o, fa_w, fa_o, rv_w, rv_o = [], [], [], 0, 0, 0, 0
    ff_w = ff_o = 0
    jr_w = jr_o = jn = 0
    for r in Y3:
        y = r["year"]
        F_ = sorted([a for a in acts[y] if a["finalist"]], key=lambda a: -a["total"])
        w = [a for a in F_ if a["winner"]][0]
        others = [a for a in F_ if not a["winner"]]
        diffs.append(w["total"] - sum(a["total"] for a in others) / 2)
        pos_w.append(w["pos"])
        pos_o += [a["pos"] for a in others]
        fa_w += first_seen[w["act"]] == y
        fa_o += sum(first_seen[a["act"]] == y for a in others)
        ff_w += first_final[w["act"]] == y
        ff_o += sum(first_final[a["act"]] == y for a in others)
        rv_w += w["revival"]
        rv_o += sum(a["revival"] for a in others)
    P(f"優勝組の合計 − 他 2 組の平均(20 大会): " + ", ".join(f"{x:g}" for x in sorted(diffs)) + f"。負(他 2 組の平均より低い)の大会 {sum(x < 0 for x in diffs)}")
    P(f"ファーストラウンドの出番: 優勝組の平均 {Fr(sum(pos_w), len(pos_w))} = {float(Fr(sum(pos_w), len(pos_w))):.4f}、他の進出組の平均 {Fr(sum(pos_o), len(pos_o))} = {float(Fr(sum(pos_o), len(pos_o))):.4f}")
    later = sum(1 for r in Y3 for _ in [0] if int(r["winner_first_round_position"]) == max(map(int, r["first_round_positions_by_place"].split(";"))))
    P(f"優勝組が 3 組の中でファーストラウンドの出番が最も遅かった大会: {later}/20(無作為なら 1/3)")
    P(f"初出場(その年が最初の決勝 = ファーストラウンドへの初出場、このデータの範囲): 優勝組 {fa_w}/20、他の進出組 {fa_o}/40")
    P(f"最終決戦への初進出(このデータの範囲): 優勝組 {ff_w}/20、他の進出組 {ff_o}/40")
    P(f"敗者復活: 優勝組 {rv_w}/20、他の進出組 {rv_o}/40")
    with open(os.path.join(o, "final_summary.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
