"""Assign a style type to each act from its Wikipedia article (rules in data/styles_rules.md).

Usage: python3 -I scripts/classify_styles.py work raw/styles data/styles.csv
Reads work/acts_names.csv (year, order, act), work/style_titles.csv and raw/styles/*.wiki only.
"""
import csv
import hashlib
import os
import re
import sys

wdir, sdir, outp = sys.argv[1:4]
titles = {}
with open(os.path.join(wdir, "style_titles.csv"), encoding="utf-8") as fh:
    for r in csv.DictReader(fh):
        titles[r["act"]] = r["title"]
redir = {}
rp = os.path.join(wdir, "style_redirects.txt")
if os.path.exists(rp):
    with open(rp, encoding="utf-8") as fh:
        for line in fh:
            a, b = line.rstrip("\n").split(" -> ")
            redir[a] = b
A_TERMS = ["しゃべくり"]
B_TERMS = ["コント漫才", "漫才コント"]


def section(text):
    text = re.sub(r"<ref[^>/]*/>", "", text)
    text = re.sub(r"<ref[^>]*>.*?</ref>", "", text, flags=re.S)
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    # keep only the displayed text of wiki links: [[target|shown]] -> shown, [[target]] -> target
    text = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", text)
    out, on = [], False
    for line in text.split("\n"):
        m = re.match(r"^(=+)\s*(.*?)\s*=+\s*$", line)
        if m and len(m.group(1)) == 2:
            on = "芸風" in m.group(2)
            continue
        if on:
            out.append(line)
    return "\n".join(out) if out else None


def phrase(sec, terms):
    for t in terms:
        i = sec.find(t)
        if i >= 0:
            return sec[max(0, i - 20):i + len(t) + 20].replace("\n", " ").replace(",", "、")
    return ""


style = {}
for act, title in titles.items():
    f = os.path.join(sdir, hashlib.sha1(act.encode()).hexdigest()[:16] + ".wiki")
    with open(f, encoding="utf-8") as fh:
        text = fh.read()
    sec = section(text)
    page = redir.get(act, title)
    url = "https://ja.wikipedia.org/wiki/" + page.replace(" ", "_")
    if sec is None:
        style[act] = ("unknown", url, "(芸風の節なし)", "none")
        continue
    a = any(t in sec for t in A_TERMS)
    b = any(t in sec for t in B_TERMS)
    if a and b:
        style[act] = ("mixed", url, phrase(sec, A_TERMS) + " / " + phrase(sec, B_TERMS), "none")
    elif a:
        style[act] = ("A", url, phrase(sec, A_TERMS), "high")
    elif b:
        style[act] = ("B", url, phrase(sec, B_TERMS), "high")
    else:
        style[act] = ("C", url, "(芸風の節に該当語なし)", "low")
rows = []
with open(os.path.join(wdir, "acts_names.csv"), encoding="utf-8") as fh:
    for r in csv.DictReader(fh):
        s = style[r["act"]]
        rows.append(dict(act=r["act"], year=r["year"], style=s[0] if s[0] in ("A", "B") else "unknown", style_broad=s[0],
                         source=s[1], phrase=s[2], confidence=s[3]))
with open(outp, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=["act", "year", "style", "style_broad", "source", "phrase", "confidence"])
    w.writeheader()
    w.writerows(rows)
import collections
print("acts:", collections.Counter(v[0] for v in style.values()))
print("appearances:", collections.Counter(r["style"] for r in rows), collections.Counter(r["style_broad"] for r in rows))
print("2015-2025 appearances:", collections.Counter(r["style_broad"] for r in rows if int(r["year"]) >= 2015))
