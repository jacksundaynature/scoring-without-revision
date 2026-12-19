"""Map each act name to a Wikipedia article title, from links in the saved contest pages.

Usage: python3 -I scripts/style_titles.py data raw/wiki work/style_titles.csv
Reads only the columns year, order, act of data/m1_acts.csv (no score column is read).
Writes work/acts_names.csv (year, order, act) and work/style_titles.csv (act, title, how).
"""
import csv
import collections
import os
import re
import sys

d, wdir, outp = sys.argv[1:4]
names = []
with open(os.path.join(d, "m1_acts.csv"), encoding="utf-8") as fh:
    for r in csv.DictReader(fh):
        names.append((r["year"], r["order"], r["act"]))
with open(os.path.join(os.path.dirname(outp), "acts_names.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["year", "order", "act"])
    w.writerows(names)
text = ""
for fn in sorted(os.listdir(wdir)):
    if fn.endswith(".wiki"):
        with open(os.path.join(wdir, fn), encoding="utf-8") as fh:
            text += fh.read() + "\n"
links = collections.defaultdict(collections.Counter)
for tgt, lab in re.findall(r"\[\[([^\]|#]+)(?:\|([^\]]+))?\]\]", text):
    lab = (lab or tgt).strip().replace("'''", "")
    links[lab][tgt.strip()] += 1
rows = []
for act in sorted({a for _, _, a in names}):
    if links.get(act):
        tgt, _ = links[act].most_common(1)[0]
        rows.append(dict(act=act, title=tgt, how="link"))
    else:
        rows.append(dict(act=act, title=act, how="name"))
with open(outp, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=["act", "title", "how"])
    w.writeheader()
    w.writerows(rows)
print(len(rows), collections.Counter(r["how"] for r in rows))
