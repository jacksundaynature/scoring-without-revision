#!/usr/bin/env python3
"""Build a 22-contest data directory: the 21 contests of data/ plus the 2026 contest.

usage: python3 -I make_data22.py DATA_DIR SCORES_2026.csv FINAL_2026.csv REPECHAGE_POSITION OUT_DIR
  DATA_DIR            : data/ of the repository (2001-2010, 2015-2025)
  SCORES_2026.csv     : year,order,act,judge,score      (scripts/prereg/results_2026/scores_2026.csv)
  FINAL_2026.csv      : year,final_order,act,judge,vote (scripts/prereg/results_2026/final_2026.csv)
  REPECHAGE_POSITION  : running position of the act that entered through the repechage (10 in 2026)
  OUT_DIR             : receives m1_scores.csv, m1_final.csv, m1_acts.csv, m1_judges.csv

First-round places: total, then the number of judges scoring one act above the other (data/rules.md).
Final placing: most votes wins; equal votes go to the better first-round place.
The judges of 2026 are those of 2025 (the same short labels); their full names are copied from 2025.
"""
import csv
import os
import shutil
import sys

D, SC, FV, REV, O = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), sys.argv[5]
os.makedirs(O, exist_ok=True)
for f in ("m1_scores.csv", "m1_final.csv", "m1_acts.csv", "m1_judges.csv"):
    shutil.copy(os.path.join(D, f), os.path.join(O, f))
sc = list(csv.DictReader(open(SC, encoding="utf-8")))
fv = list(csv.DictReader(open(FV, encoding="utf-8")))
assert {r["year"] for r in sc + fv} == {"2026"}


def app(f, rows):
    p = os.path.join(O, f)
    s = open(p, encoding="utf-8").read()
    with open(p, "a", encoding="utf-8", newline="") as h:
        if not s.endswith("\n"):
            h.write("\n")
        csv.writer(h, lineterminator="\n").writerows(rows)


app("m1_scores.csv", [[r["year"], r["order"], r["act"], r["judge"], r["score"]] for r in sc])
app("m1_final.csv", [[r["year"], r["final_order"], r["act"], r["judge"], r["vote"]] for r in fv])
judges = []
for r in sc:
    if r["judge"] not in judges:
        judges.append(r["judge"])
s = {(r["act"], r["judge"]): int(r["score"]) for r in sc}
order = {r["act"]: int(r["order"]) for r in sc}
tot = {a: sum(s[a, j] for j in judges) for a in order}


def better(a, b):
    if tot[a] != tot[b]:
        return tot[a] > tot[b]
    ma = sum(s[a, j] > s[b, j] for j in judges)
    mb = sum(s[b, j] > s[a, j] for j in judges)
    assert ma != mb, "unresolved first-round tie"
    return ma > mb


rank = sorted(order, key=lambda a: -sum(better(a, b) for b in order if b != a))
fo = {r["act"]: r["final_order"] for r in fv}
votes = {}
for r in fv:
    votes[r["act"]] = votes.get(r["act"], 0) + int(r["vote"])
assert set(fo) == set(rank[:3])
fin = sorted(fo, key=lambda a: (-votes[a], rank.index(a)))
placing = {fin[0]: "優勝", fin[1]: "2位", fin[2]: "3位"}
app("m1_acts.csv", [[2026, order[a], a, tot[a], int(order[a] == REV), int(a in fo), fo.get(a, ""),
                     votes.get(a, ""), placing.get(a, f"{rank.index(a) + 1}位")]
                    for a in sorted(order, key=order.get)])
full = {r["judge"]: r["judge_full"] for r in csv.DictReader(open(os.path.join(D, "m1_judges.csv"), encoding="utf-8"))
        if r["year"] == "2025"}
assert set(judges) == set(full), "the 2026 panel is expected to be the 2025 panel"
app("m1_judges.csv", [[2026, j, full[j], i + 1] for i, j in enumerate(judges)])
print(f"wrote {O}: 2026 with {len(order)} acts, {len(judges)} judges, finalists by place "
      f"{[order[a] for a in rank[:3]]} (running positions), votes {[votes[a] for a in rank[:3]]}")
