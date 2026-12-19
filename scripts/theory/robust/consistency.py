#!/usr/bin/env python3
"""Consistency of out/data_exact.csv (t = 1 for the official sum, single erasures) with the earlier tables
outputs/data/manipulation.csv and leave_one_out.csv (main case: all voters; the '[special7]' rows excluded).
usage: python3 consistency.py > out/consistency.txt"""
import csv, collections
R = {int(r["year"]): r for r in csv.DictReader(open("out/data_exact.csv", encoding="utf-8")) if r["ref"] == "published"}
man = collections.defaultdict(lambda: collections.defaultdict(bool))
for r in csv.DictReader(open("../../../outputs/data/manipulation.csv", encoding="utf-8")):
    if "[" in r["year"]: continue
    man[int(r["year"])][r["range"]] |= bool(r["can_enter_topK"])
loo = collections.defaultdict(bool)
for r in csv.DictReader(open("../../../outputs/data/leave_one_out.csv", encoding="utf-8")):
    if "[" in r["year"]: continue
    loo[int(r["year"])] |= (r["topK_change"] == "変わる")
bad = 0
for y in sorted(R):
    a = (R[y]["sum_official|judge"] == "1") == man[y]["used"]
    b = (R[y]["sum_official|0-100"] == "1") == man[y]["0-100"]
    c = (R[y]["sum_official|erase"] == "1") == loo[y]
    bad += (not a) + (not b) + (not c)
    print(y, "single judge, own range:", a, "| single judge, 0-100:", b, "| single erasure:", c)
print("disagreements:", bad)
