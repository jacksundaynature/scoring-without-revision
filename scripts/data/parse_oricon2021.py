"""Parse ORICON NEWS article 2218321 (M-1 2021 judge-by-judge scores).

Usage: python3 -I scripts/parse_oricon2021.py <html> <out.csv>
Format in the article text: 【審査員】 act：NN点／act：NN点／... 最高：...
"""
import csv
import html
import re
import sys

b = open(sys.argv[1], "rb").read()
for enc in ("utf-8", "cp932", "euc-jp"):
    try:
        s = b.decode(enc)
        break
    except UnicodeDecodeError:
        continue
s = re.sub(r"<script.*?</script>|<style.*?</style>", "", s, flags=re.S | re.I)
t = html.unescape(re.sub(r"<[^>]+>", " ", s))
t = re.sub(r"\s+", " ", t)
i = t.find("各審査員の採点 【")
t = t[i:]
rows = []
for m in re.finditer(r"【([^】]+)】(.*?)最高", t):
    judge = m.group(1).strip()
    for act, sc in re.findall(r"([^：／\s][^：／]*?)\s*：\s*(\d+)点", m.group(2)):
        rows.append((2021, act.strip(), judge, int(sc)))
with open(sys.argv[2], "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["year", "act", "judge_full", "score"])
    w.writerows(rows)
print(len(rows), sorted(set(r[2] for r in rows)))
