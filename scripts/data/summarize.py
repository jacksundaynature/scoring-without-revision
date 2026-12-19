"""Generate out/summary.md from the CSV outputs of analyze.py (so that every list/number
in the write-up is a program output).
Usage: python3 -I scripts/summarize.py out
"""
import collections
import csv
import os
import sys


def load(p):
    with open(p, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main():
    o = sys.argv[1]
    R = load(os.path.join(o, "rules.csv"))
    L = load(os.path.join(o, "leave_one_out.csv"))
    M = load(os.path.join(o, "manipulation.csv"))
    V = load(os.path.join(o, "margin.csv"))
    C = load(os.path.join(o, "condorcet.csv"))
    F = load(os.path.join(o, "final_round.csv"))
    out = []
    P = out.append
    main_years = lambda y: "[" not in y
    P("# 集計の要約(analyze.py の出力から自動生成)\n")
    P("## 1. 規則によって決勝進出組(上位 K 組)または 1 位通過が実際と変わる回\n")
    P("「実際」= 公式規則(合計点、同点は高い点をつけた審査員の人数)。2001 年は K=2、他は K=3。\n")
    P("| 年 | 規則 | 上位 K 組 | 実際との比較 | 1 位 | 実際との比較 |")
    P("|---|---|---|---|---|---|")
    years_k, years_1 = collections.OrderedDict(), collections.OrderedDict()
    for r in R:
        if r["rule"] == "Smith集合":
            continue
        dk = r["topK_vs_actual"] not in ("同じ",)
        d1 = r["first_vs_actual"] not in ("同じ",)
        if dk or d1:
            P(f"| {r['year']} | {r['rule']} | {r['topK']} | {r['topK_vs_actual']} | {r['first']} | {r['first_vs_actual']} |")
        if main_years(r["year"]):
            if r["topK_vs_actual"] == "異なる" or r["topK_vs_actual"].startswith("異なる"):
                years_k.setdefault(r["year"], []).append(r["rule"])
            if r["first_vs_actual"] == "異なる":
                years_1.setdefault(r["year"], []).append(r["rule"])
    P("")
    P(f"- 上位 K 組が実際と確定的に異なる規則がある回: {len(years_k)} 回 — " +
      "; ".join(f"{y}({', '.join(v)})" for y, v in years_k.items()))
    P(f"- 1 位通過が実際と確定的に異なる規則がある回: {len(years_1)} 回 — " +
      "; ".join(f"{y}({', '.join(v)})" for y, v in years_1.items()))
    P("- (Kemeny で最適順位が複数あり、その一部でのみ異なる場合は「最適順位により異なる」とし、上の 2 行には数えない。)\n")

    P("## 2. Condorcet 勝者と Smith 集合\n")
    cw = [r for r in C if main_years(r["year"]) and r["condorcet_winner"]]
    same = [r for r in cw if "{" + r["condorcet_winner"] + "}" == r["official_first"]]
    nocw = [r["year"] for r in C if main_years(r["year"]) and not r["condorcet_winner"]]
    P(f"- Condorcet 勝者(全組に対し、高い点をつけた審査員が多い組)が存在: {len(cw)}/{sum(1 for r in C if main_years(r['year']))} 回。"
      f"そのうち公式の 1 位通過と一致: {len(same)} 回。")
    P(f"- 存在しない回: {', '.join(nocw)}(いずれも上位 2 組の対戦が同数で、Smith 集合は 2 組)")
    P(f"- Smith 集合が決勝進出組に含まれる回: {sum(int(r['smith_subset_of_finalists']) for r in C if main_years(r['year']))} 回\n")

    P("## 3. 頑健さ\n")
    P("注(審査員名): 2001 年の「石井」「鴻上」、2006 年の「大竹」「洋七」は、公式アーカイブでは列見出しが入れ替わっているが、"
      "放送映像の確認で Wikipedia の対応が正しいことを確かめた(data/sources.md)。以下の名前は Wikipedia の対応による。\n")
    Lm = [r for r in L if main_years(r["year"])]
    P(f"- (a) 審査員 1 人を除く: {len(Lm)} 通りのうち、決勝進出組が変わる {sum(r['topK_change']=='変わる' for r in Lm)} 通り、"
      f"1 位通過が変わる {sum(r['first_change']=='変わる' for r in Lm)} 通り。")
    by = collections.OrderedDict()
    for r in Lm:
        if r["topK_change"] == "変わる":
            by.setdefault(r["year"], []).append(r["removed"])
    P("  - 決勝進出組が変わる除外: " + "; ".join(f"{y}: {', '.join(v)}" for y, v in by.items()))
    for rng in ("used", "0-100"):
        Mm = [r for r in M if main_years(r["year"]) and r["range"] == rng]
        P(f"- (b) 1 人の審査員が自分の点だけを [{'その年に使った最低点, 最高点' if rng=='used' else '0, 100'}] の範囲で変える: "
          f"{len(Mm)} 人・年のうち決勝進出組を変えられる {sum(1 for r in Mm if r['can_enter_topK'])}、"
          f"1 位通過を変えられる {sum(1 for r in Mm if r['can_become_first'])}。")
    no = collections.OrderedDict()
    for r in M:
        if main_years(r["year"]) and r["range"] == "used" and not r["can_enter_topK"]:
            no.setdefault(r["year"], []).append(r["judge"])
    P("  - 使った範囲内では決勝進出組を変えられない審査員: " + "; ".join(f"{y}: {', '.join(v)}" for y, v in no.items()))
    P("- (c) margin of victory(点数の変更の絶対値の総和の最小値):\n")
    P("| 年 | 決勝進出組を変える最小量 | その組 (入る>出る) | 1 位通過を変える最小量 | その組 |")
    P("|---|---|---|---|---|")
    for r in V:
        P(f"| {r['year']} | {r['mov_topK']} | {r['pair_topK']} | {r['mov_first']} | {r['pair_first']} |")
    P("")
    P("## 4. 最終決戦(記述のみ)\n")
    P("| 年 | 票数 | 票=ファーストの単独最高点の組 | 最高点が同点 | 票≠最高点の組 | 実際の票 | ファーストの点から読む票(同点は等分) | 優勝 | 1 位通過 |")
    P("|---|---|---|---|---|---|---|---|---|")
    for r in F:
        P(f"| {r['year']} | {r['judges']} | {r['vote_eq_unique_fav']} | {r['fav_tied']} | {r['vote_ne_fav']} | {r['actual_votes']} | {r['implied_votes']} | {r['champion']} | {r['first_round_1st']} |")
    tot = sum(int(r["judges"]) for r in F)
    P(f"\n合計 {tot} 票のうち、票=単独最高点 {sum(int(r['vote_eq_unique_fav']) for r in F)}、同点 {sum(int(r['fav_tied']) for r in F)}、"
      f"異なる {sum(int(r['vote_ne_fav']) for r in F)}。優勝 = 1 位通過の回: "
      f"{sum(1 for r in F if '{'+r['champion']+'}' == r['first_round_1st'])}/{len(F)}。")
    with open(os.path.join(o, "summary.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
