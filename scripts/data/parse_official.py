"""Parse the official M-1 archive pages (raw/official) into tidy CSVs.

Usage: python3 -I scripts/parse_official.py raw/official work
Input is untrusted data; we only extract names/numbers.
Outputs: off_scores.csv (year,act,judge_full,score), off_totals.csv (year,act,total),
         off_final.csv (year,act,judge_full,vote)

Judge names for 2022-2025 are rendered by CSS sprites (class nameK). The
sprite images were read by eye; the mapping is the constant SPRITE below
(see data/sources.md).
2021: the official page shows scores as images only -> not parsed.
"""
import csv
import html
import os
import re
import sys

SPRITE = {
    2022: ["立川志らく", "富澤たけし", "中川家・礼二", "博多大吉", "塙宣之", "松本人志", "山田邦子"],
    2023: ["海原ともこ", "富澤たけし", "中川家・礼二", "博多大吉", "塙宣之", "松本人志", "山田邦子"],
    2024: ["石田明", "海原ともこ", "柴田英嗣", "哲夫", "博多大吉", "塙宣之", "山内健司", "中川家・礼二", "若林正恭"],
    2025: ["海原ともこ", "駒場孝", "後藤輝基", "柴田英嗣", "哲夫", "博多大吉", "塙宣之", "山内健司", "中川家・礼二"],
}


def read(p):
    b = open(p, "rb").read()
    for enc in ("utf-8", "cp932", "euc-jp"):
        try:
            return b.decode(enc)
        except UnicodeDecodeError:
            pass
    return b.decode("utf-8", "replace")


def clean(s):
    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s)
    s = s.replace("\u00a0", " ")
    return re.sub(r"\s+", "", s)


def old_format(y, s):
    """2001-2010 (and 2015-2020 table pages)."""
    scores, totals, finals = [], [], []
    tables = re.findall(r"<table[^>]*>(.*?)</table>", s, flags=re.S | re.I)
    for t in tables:
        trs = re.findall(r"<tr[^>]*>(.*?)</tr>", t, flags=re.S | re.I)
        if len(trs) < 9:
            continue
        rows = []
        for tr in trs:
            cells = re.findall(r"<t([dh])([^>]*)>(.*?)</t[dh]>", tr, flags=re.S | re.I)
            rows.append(cells)
        hdr = rows[0]
        names = []
        for kind, attr, inner in hdr:
            alts = re.findall(r'alt="([^"]*)"', inner)
            names.append(clean(alts[0]) if alts else clean(inner))
        if not any("総合" in n for n in names):
            continue
        # judge columns = header cells that are not labels
        label = {"コンビ名", "総合得点", "順位", "会場票", "", "&nbsp;"}
        tot_idx = [i for i, n in enumerate(names) if "総合" in n][0]
        for cells in rows[1:]:
            vals = [clean(c[2]) for c in cells]
            attrs = [c[1] for c in cells]
            if len(vals) != len(names):
                continue
            # act name column: first non-numeric cell
            act_i = [i for i, v in enumerate(vals) if not re.fullmatch(r"[0-9０-９]+", v)][0]
            act = vals[act_i]
            total = int(vals[tot_idx])
            totals.append((y, act, total))
            base_bg = re.findall(r'BGCOLOR="([^"]*)"', attrs[act_i], flags=re.I)
            for i, n in enumerate(names):
                if i in (act_i, tot_idx) or n in label or "最終決戦" in n:
                    continue
                if not re.fullmatch(r"\d+", vals[i]):
                    continue
                scores.append((y, act, n, int(vals[i])))
                bg = re.findall(r'BGCOLOR="([^"]*)"', attrs[i], flags=re.I)
                gold = "bg-gold" in attrs[i]
                span = (y == 2015 and "<span>" in cells[i][2])
                if gold or span or (bg and bg[0].upper() in ("#FFCCCC", "#FFCCFF")):
                    finals.append((y, act, n, 1))
            if "会場票" in names:
                gi = names.index("会場票")
                scores.append((y, act, "会場票(3会場計)", int(vals[gi])))
        break
    return scores, totals, finals


def new_format(y, s):
    scores, totals, finals = [], [], []
    names = SPRITE[y]
    s = re.sub(r"<svg.*?</svg>", "", s, flags=re.S)
    s = re.sub(r"&#x([0-9A-Fa-f]+);", lambda m: chr(int(m.group(1), 16)), s)
    i1 = s.find("ファーストラウンド</h3>")
    i2 = s.find("最終決戦</h3>")
    assert i1 >= 0 and i2 >= 0
    first = s[i1:i2] if i2 > i1 else s[i1:]
    fin = s[i2:i2 + 20000]
    items = re.split(r'<li class="result__item">', first)[1:]
    for it in items:
        act = clean(re.findall(r'result__item-name">(.*?)</p>', it, flags=re.S)[0])
        tot = clean(re.findall(r'result__item-mark">(.*?)</p>', it, flags=re.S)[0])
        totals.append((y, act, int(tot.replace("点", ""))))
        for sc, k in re.findall(r'<div class="score">\s*(\d+)\s*</div>\s*<div class="name(\d+)"', it):
            scores.append((y, act, names[int(k) - 1], int(sc)))
    items = re.split(r'<li class="result__item">', fin)[1:4]
    for it in items:
        act = clean(re.findall(r'result__item-name">(.*?)</p>', it, flags=re.S)[0])
        for mark, k in re.findall(r'<div class="score">(.*?)</div>\s*<div class="name(\d+)"', it, flags=re.S):
            v = 1 if clean(mark) in ("★", "☆", "\u2605") else 0
            if v:
                finals.append((y, act, names[int(k) - 1], 1))
    return scores, totals, finals


def main():
    src, outdir = sys.argv[1], sys.argv[2]
    S, T, F = [], [], []
    for y in list(range(2001, 2011)) + list(range(2015, 2026)):
        if y == 2021:
            continue
        s = read(os.path.join(src, f"final_{y}.html"))
        if y in SPRITE:
            a, b, c = new_format(y, s)
        else:
            a, b, c = old_format(y, s)
        print(y, "scores", len(a), "acts", len(b), "votes", len(c))
        S += a
        T += b
        F += c
    os.makedirs(outdir, exist_ok=True)
    for name, hdr, rows in [("off_scores.csv", ["year", "act", "judge_full", "score"], S),
                            ("off_totals.csv", ["year", "act", "total"], T),
                            ("off_final.csv", ["year", "act", "judge_full", "vote"], F)]:
        with open(os.path.join(outdir, name), "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(hdr)
            w.writerows(rows)


if __name__ == "__main__":
    main()
