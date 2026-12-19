#!/usr/bin/env python3
"""Pool the adjacent share of the second-order cell mass over acts (mass-weighted; acts with a
non-positive mass estimate or nan share are skipped). usage: python3 cells_pool.py out/cells_n7_Talt.txt"""
import re, sys
t = open(sys.argv[1]).read()
for blk in t.split('## mechanism ')[1:]:
    name = blk.split()[0]; A = B = C = D = 0.0
    for m in re.finditer(r"^\| \d \(type .*?\| ([-\d.e+]+) \| ([\w.]+) \| ([-\d.e+]+) \| ([\w.]+) \|", blk, re.M):
        r1, s1, r2, s2 = m.groups(); r1 = float(r1); r2 = float(r2)
        if s1 != 'nan' and r1 > 0: A += r1; B += r1 * float(s1)
        if s2 != 'nan' and r2 > 0: C += r2; D += r2 * float(s2)
    print(f"{name}: adjacent share, pairs containing the act {B/A:.3f}; pairs of two other acts {D/C:.3f} (baseline 0.286)")
