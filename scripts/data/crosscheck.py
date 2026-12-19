"""Cross-check Wikipedia-derived data against the official site (and ORICON for 2021),
and against the m1-order-effect repository (2017-2025; derived from Wikipedia/official,
so NOT independent; used only as a transcription check).

Usage: python3 -I scripts/crosscheck.py work raw/gh out/crosscheck.txt
Writes a human-readable report and work/discrepancies.csv.
"""
import csv
import collections
import os
import sys
import unicodedata


def nact(s):
    s = unicodedata.normalize("NFKC", s)
    return "".join(ch for ch in s if not ch.isspace()).replace("・", "").upper()


def load(p):
    with open(p, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def judge_match(short, full):
    short = short.replace("一般:", "")
    full = full.replace("｜", "ー")
    return short in full


def main():
    work, gh, outp = sys.argv[1], sys.argv[2], sys.argv[3]
    W = load(os.path.join(work, "wiki_scores.csv"))
    WT = load(os.path.join(work, "wiki_totals.csv"))
    WF = load(os.path.join(work, "wiki_final.csv"))
    O = load(os.path.join(work, "off_scores.csv")) + load(os.path.join(work, "oricon2021_scores.csv"))
    OT = load(os.path.join(work, "off_totals.csv"))
    OF = load(os.path.join(work, "off_final.csv"))
    lines = []
    disc = []

    def log(*a):
        lines.append(" ".join(str(x) for x in a))

    years = sorted({int(r["year"]) for r in W})
    wjudges = collections.defaultdict(list)
    for r in W:
        y = int(r["year"])
        if r["judge"] not in wjudges[y]:
            wjudges[y].append(r["judge"])
    ojudges = collections.defaultdict(list)
    for r in O:
        y = int(r["year"])
        if r["judge_full"] not in ojudges[y]:
            ojudges[y].append(r["judge_full"])

    n_cmp = n_bad = 0
    for y in years:
        wj = [j for j in wjudges[y] if not j.startswith("一般:")]
        oj = [j for j in ojudges[y] if not j.startswith("会場票")]
        # alias map
        amap = {}
        for a in wj:
            c = [b for b in oj if judge_match(a, b)]
            if len(c) == 1:
                amap[a] = c[0]
        log(f"== {y}: wiki judges {wj}")
        log(f"   official/2nd-source judges {oj}")
        unm = [a for a in wj if a not in amap]
        if unm:
            log("   UNMAPPED judges:", unm)
        ws = {(nact(r["act"]), r["judge"]): int(r["score"]) for r in W if int(r["year"]) == y}
        os_ = {(nact(r["act"]), r["judge_full"]): int(r["score"]) for r in O if int(r["year"]) == y}
        wacts = sorted({k[0] for k in ws})
        oacts = sorted({k[0] for k in os_})
        if set(wacts) != set(oacts):
            log("   ACT NAME MISMATCH", set(wacts) ^ set(oacts))
        if not os_:
            log("   no second source")
            continue
        for a in wacts:
            for j in wj:
                if j not in amap:
                    continue
                n_cmp += 1
                v1 = ws.get((a, j))
                v2 = os_.get((a, amap[j]))
                if v1 != v2:
                    n_bad += 1
                    disc.append((y, a, j, amap[j], v1, v2))
            if y == 2001:
                g = sum(ws[(a, "一般:" + c)] for c in ("札幌", "大阪", "福岡"))
                n_cmp += 1
                if g != os_.get((a, "会場票(3会場計)")):
                    n_bad += 1
                    disc.append((y, a, "一般3会場計", "会場票", g, os_.get((a, "会場票(3会場計)"))))
        # column-permutation diagnosis: which official column has identical vectors to which wiki column
        vec_w = {j: tuple(ws.get((a, j)) for a in wacts) for j in wj}
        vec_o = {j: tuple(os_.get((a, j)) for a in wacts) for j in oj}
        for j in wj:
            same = [k for k in oj if vec_o[k] == vec_w[j]]
            if j in amap and amap[j] not in same:
                log(f"   column check: wiki '{j}' vector equals official columns {same} (name-matched column: {amap[j]})")
        # totals
        wt = {nact(r["act"]): int(r["total_published"]) for r in WT if int(r["year"]) == y}
        ot = {nact(r["act"]): int(r["total"]) for r in OT if int(r["year"]) == y}
        for a in wacts:
            s = sum(v for (b, j), v in ws.items() if b == a)
            if s != wt[a]:
                log(f"   WIKI SUM != WIKI TOTAL {a}: {s} vs {wt[a]}")
                disc.append((y, a, "TOTAL(wiki sum vs wiki total)", "", s, wt[a]))
            if ot and ot.get(a) != wt[a]:
                log(f"   TOTAL MISMATCH {a}: wiki {wt[a]} official {ot.get(a)}")
                disc.append((y, a, "TOTAL(wiki vs official)", "", wt[a], ot.get(a)))
        # final votes
        wv = {(nact(r["act"]), r["judge"]) for r in WF if int(r["year"]) == y and r["vote"] == "1"}
        ov = {(nact(r["act"]), r["judge_full"]) for r in OF if int(r["year"]) == y}
        if ov:
            wv2 = {(a, amap.get(j, j)) for a, j in wv}
            if wv2 != ov:
                log("   FINAL VOTE MISMATCH wiki-only:", sorted(wv2 - ov), "official-only:", sorted(ov - wv2))
                for a, j in sorted(wv2 ^ ov):
                    disc.append((y, a, "FINALVOTE", j, int((a, j) in wv2), int((a, j) in ov)))
            else:
                log(f"   final votes agree ({len(ov)} votes)")
    log(f"\nSCORE CELLS COMPARED: {n_cmp}; DISAGREEING: {n_bad}")

    # third check: m1-order-effect repository
    G = load(os.path.join(gh, "m1_scores_2017_2025.csv"))
    gmap = {}
    for r in G:
        gmap[(int(r["year"]), int(r["slot"]), nact(r["combo"]), r["judge"])] = int(r["score"])
    wmap = {(int(r["year"]), int(r["order"]), nact(r["act"]), r["judge"]): int(r["score"]) for r in W}
    gj = collections.defaultdict(set)
    for k in gmap:
        gj[k[0]].add(k[3])
    nd = 0
    nc = 0
    for (y, o, a, j), v in gmap.items():
        cand = [k for k in wmap if k[0] == y and k[1] == o and k[2] == a and (k[3] in j or j in k[3])]
        if len(cand) != 1:
            log("   repo: cannot map", y, o, a, j, cand)
            continue
        nc += 1
        if wmap[cand[0]] != v:
            nd += 1
            log("   repo differs:", y, o, a, j, "wiki", wmap[cand[0]], "repo", v)
    log(f"REPO (not independent) cells compared {nc}, differing {nd}")

    with open(outp, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    with open(os.path.join(work, "discrepancies.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["year", "act", "item", "second_source_label", "wikipedia", "second_source"])
        w.writerows(disc)
    print("\n".join(lines[-3:]))
    print("discrepancies:", len(disc))


if __name__ == "__main__":
    main()
