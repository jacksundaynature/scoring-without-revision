"""Build the published data files from parsed Wikipedia tables (work/wiki_*.csv)
plus the official judge full names (work/off_scores.csv / oricon2021_scores.csv).

Usage: python3 -I scripts/build_data.py work data
Outputs:
  data/m1_scores.csv   year,order,act,judge,score            (first round, one row per cell)
  data/m1_final.csv    year,final_order,act,judge,vote        (final round, 1 = vote)
  data/m1_acts.csv     year,order,act,total_published,revival,finalist,final_order,final_votes,placing
  data/m1_judges.csv   year,judge,judge_full,col               (col = column position in the Wikipedia table)
"""
import csv
import os
import sys
import unicodedata


def load(p):
    with open(p, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main():
    work, out = sys.argv[1], sys.argv[2]
    W = load(os.path.join(work, "wiki_scores.csv"))
    WT = load(os.path.join(work, "wiki_totals.csv"))
    WR = load(os.path.join(work, "wiki_results.csv"))
    WF = load(os.path.join(work, "wiki_final.csv"))
    O = load(os.path.join(work, "off_scores.csv")) + load(os.path.join(work, "oricon2021_scores.csv"))
    os.makedirs(out, exist_ok=True)

    with open(os.path.join(out, "m1_scores.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["year", "order", "act", "judge", "score"])
        for r in W:
            w.writerow([r["year"], r["order"], r["act"], r["judge"], r["score"]])
    with open(os.path.join(out, "m1_final.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["year", "final_order", "act", "judge", "vote"])
        for r in WF:
            w.writerow([r["year"], r["final_order"], r["act"], r["judge"], r["vote"]])

    res = {}
    for r in WR:
        res[(r["year"], r["act"])] = r
    with open(os.path.join(out, "m1_acts.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["year", "order", "act", "total_published", "revival", "finalist", "final_order", "final_votes", "placing"])
        for r in WT:
            q = res[(r["year"], r["act"])]
            assert int(q["order"]) == int(r["order"]), (r, q)
            fin = 1 if q["final_votes"] != "" else 0
            w.writerow([r["year"], r["order"], r["act"], r["total_published"], q["revival"], fin,
                        q["final_order"], q["final_votes"], q["rank_label"]])

    full = {}
    for r in O:
        full.setdefault(r["year"], set()).add(r["judge_full"])
    seen = []
    for r in W:
        k = (r["year"], r["judge"])
        if k not in seen:
            seen.append(k)
    with open(os.path.join(out, "m1_judges.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["year", "judge", "judge_full", "col"])
        col = {}
        for y, j in seen:
            col[y] = col.get(y, 0) + 1
            if j.startswith("一般:"):
                fn = "一般審査員(" + j[3:] + "会場・観客100名)"
            else:
                c = [x for x in full.get(y, ()) if j in x.replace("｜", "ー")]
                fn = c[0].replace("｜", "ー") if len(c) == 1 else ""
            w.writerow([y, j, unicodedata.normalize("NFKC", fn), col[y]])
    print("ok")


if __name__ == "__main__":
    main()
