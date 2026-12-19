"""Parse Japanese Wikipedia wikitext (raw/wiki) into tidy CSVs.

Usage: python3 -I scripts/parse_wiki.py raw/wiki data
Input files are untrusted data; we only extract numbers/names from tables.
Outputs (in outdir):
  wiki_scores.csv  year,order,act,judge,score
  wiki_totals.csv  year,order,act,total_published
  wiki_results.csv year,rank_label,act,order,first_total,final_order,final_votes,revival
  wiki_final.csv   year,final_order,act,judge,vote(0/1)
"""
import csv
import os
import re
import sys

YEARS_OLD = list(range(2001, 2011))
YEARS_NEW = list(range(2015, 2026))


def strip_markup(s):
    s = re.sub(r"<ref[^>/]*/>", "", s)
    s = re.sub(r"<ref[^>]*>.*?</ref>", "", s, flags=re.S)
    # remove footnote templates (may nest one level)
    for _ in range(3):
        s = re.sub(r"\{\{[Ee]fn2?\|[^{}]*\}\}", "", s)
    s = re.sub(r"\{\{Display none\|[^{}]*\}\}", "", s)
    for _ in range(3):
        s = re.sub(r"\{\{Color\|[^|{}]*\|([^{}]*)\}\}", r"\1", s)
    s = re.sub(r"\[\[[^\]|]*\|([^\]]*)\]\]", r"\1", s)
    s = re.sub(r"\[\[([^\]]*)\]\]", r"\1", s)
    s = s.replace("'''", "").replace("''", "")
    s = re.sub(r"<del>.*?</del>", "", s)
    s = re.sub(r"<br\s*/?>", "\n", s)
    s = re.sub(r"<[^>]+>", "", s)
    s = s.replace("&nbsp;", " ")
    return s.strip()


def split_attr(cell):
    """Remove leading 'attr=...|' from a cell, ignoring | inside [[ ]] / {{ }}."""
    depth = 0
    i = 0
    while i < len(cell):
        if cell.startswith("[[", i) or cell.startswith("{{", i):
            depth += 1
            i += 2
            continue
        if cell.startswith("]]", i) or cell.startswith("}}", i):
            depth -= 1
            i += 2
            continue
        if cell[i] == "|" and depth == 0:
            pre = cell[:i]
            if pre.strip() == "" or ("=" in pre and "[[" not in pre and "{{" not in pre):
                return cell[i + 1:]
            return cell
        i += 1
    return cell


def split_cells(line, sep):
    out, depth, cur, i = [], 0, "", 0
    while i < len(line):
        if line.startswith("[[", i) or line.startswith("{{", i):
            depth += 1
            cur += line[i:i + 2]
            i += 2
            continue
        if line.startswith("]]", i) or line.startswith("}}", i):
            depth -= 1
            cur += line[i:i + 2]
            i += 2
            continue
        if depth == 0 and line.startswith(sep, i):
            out.append(cur)
            cur = ""
            i += len(sep)
            continue
        cur += line[i]
        i += 1
    out.append(cur)
    return out


def parse_tables(text):
    """Return list of tables: dict(caption, rows=[[(kind, raw, clean)]])."""
    tables = []
    lines = text.split("\n")
    i = 0
    while i < len(lines):
        if lines[i].startswith("{|"):
            depth = 1
            cap = ""
            rows = [[]]
            i += 1
            while i < len(lines) and depth > 0:
                ln = lines[i]
                if ln.startswith("{|"):
                    depth += 1
                elif ln.startswith("|}"):
                    depth -= 1
                    if depth == 0:
                        break
                elif depth == 1:
                    if ln.startswith("|+"):
                        cap = strip_markup(ln[2:])
                    elif ln.startswith("|-"):
                        rows.append([])
                    elif ln.startswith("!"):
                        for c in split_cells(ln[1:], "!!"):
                            c = split_attr(c)
                            rows[-1].append(("h", c, strip_markup(c)))
                    elif ln.startswith("|"):
                        for c in split_cells(ln[1:], "||"):
                            c = split_attr(c)
                            rows[-1].append(("d", c, strip_markup(c)))
                    elif rows[-1]:
                        k, raw, cl = rows[-1][-1]
                        raw = raw + "\n" + ln
                        rows[-1][-1] = (k, raw, strip_markup(raw))
                i += 1
            tables.append({"caption": cap, "rows": [r for r in rows if r]})
        i += 1
    return tables


def norm_act(s):
    s = s.split("\n")[0].strip()
    return s


def year_sections(main_text):
    secs = {}
    parts = re.split(r"\n=== 第\d+回（(\d{4})年） ===\n", main_text)
    for k in range(1, len(parts), 2):
        y = int(parts[k])
        body = parts[k + 1].split("\n== ")[0]
        secs[y] = body
    return secs


def main():
    src, outdir = sys.argv[1], sys.argv[2]
    main_text = open(os.path.join(src, "main.wiki"), encoding="utf-8").read()
    secs = year_sections(main_text)
    texts = {}
    for y in YEARS_OLD:
        texts[y] = secs[y]
    for y in YEARS_NEW:
        texts[y] = open(os.path.join(src, f"{y}.wiki"), encoding="utf-8").read()

    scores, totals, results, finals = [], [], [], []
    for y, text in sorted(texts.items()):
        tabs = parse_tables(text)
        # results table: first table whose header contains 順位 and 出番
        res = [t for t in tabs if t["rows"] and any(c[2] == "順位" for c in t["rows"][0])
               and any("最終決戦" in c[2] for c in t["rows"][0])]
        sc = [t for t in tabs if "得点詳細" in t["caption"] and "得票" not in t["caption"]]
        fv = [t for t in tabs if "最終決戦得票詳細" in t["caption"]]
        assert len(sc) == 1, (y, [t["caption"] for t in tabs])
        # ---- score detail
        t = sc[0]
        hdr = [c[2] for c in t["rows"][0]]
        body = t["rows"][1:]
        if y == 2001:
            hdr2 = [c[2] for c in t["rows"][1]]
            # hdr2: 合計 札幌 大阪 福岡 合計 きよし ...
            judges = ["一般:札幌", "一般:大阪", "一般:福岡"] + hdr2[5:]
            body = t["rows"][2:]
            for r in body:
                vals = [c[2] for c in r]
                order = int(vals[0])
                act = norm_act(vals[1])
                tot = int(vals[2])
                gen = [int(v) for v in vals[4:7]]
                spec = [int(v) for v in vals[8:15]]
                assert int(vals[3]) == sum(gen) and int(vals[7]) == sum(spec), (y, act)
                totals.append((y, order, act, tot))
                for j, s in zip(judges, gen + spec):
                    scores.append((y, order, act, j, s))
        else:
            judges = hdr[3:]
            for r in body:
                vals = [c[2] for c in r]
                order = int(vals[0])
                act = norm_act(vals[1])
                tot = int(vals[2])
                ss = [int(v) for v in vals[3:]]
                assert len(ss) == len(judges), (y, act, vals)
                totals.append((y, order, act, tot))
                for j, s in zip(judges, ss):
                    scores.append((y, order, act, j, s))
        # ---- results table
        if res:
            t = res[0]
            for r in t["rows"]:
                if r[0][0] == "h":
                    continue
                raw = [c[1] for c in r]
                vals = [c[2].split("\n")[0].strip() for c in r]
                rank = vals[0]
                act = norm_act(vals[1])
                revival = int(any("敗者復活組" in x for x in raw[1:]))
                ords = [v for v in vals if re.fullmatch(r"\d+番", v)]
                pts = [v for v in vals if re.fullmatch(r"\d+点", v)]
                votes = [v for v in vals if re.fullmatch(r"\d+票", v)]
                fo = [v for v in vals if v in ("先攻", "後攻")]
                order = int(ords[0][:-1]) if ords else None
                ftot = int(pts[0][:-1]) if pts else None
                if fo:
                    forder = 1 if fo[0] == "先攻" else 2
                else:
                    forder = int(ords[1][:-1]) if len(ords) > 1 else None
                fvotes = int(votes[0][:-1]) if votes else None
                results.append((y, rank, act, order, ftot, forder, fvotes, revival))
        # ---- final votes
        if fv:
            t = fv[0]
            hdr = [c[2] for c in t["rows"][0]]
            judges = hdr[3:]
            for r in t["rows"][1:]:
                vals = [c[2] for c in r]
                fo = vals[0]
                fo = {"先攻": "1", "後攻": "2"}.get(fo, fo)
                act = norm_act(vals[1])
                marks = vals[3:]
                while len(marks) < len(judges):
                    marks.append("")
                nvote = int(vals[2])
                v = [1 if "★" in m else 0 for m in marks[:len(judges)]]
                assert sum(v) == nvote, (y, act, vals)
                for j, x in zip(judges, v):
                    finals.append((y, int(fo), act, j, x))

    os.makedirs(outdir, exist_ok=True)

    def w(name, hdr, rows):
        with open(os.path.join(outdir, name), "w", newline="", encoding="utf-8") as f:
            cw = csv.writer(f)
            cw.writerow(hdr)
            cw.writerows(rows)

    w("wiki_scores.csv", ["year", "order", "act", "judge", "score"], scores)
    w("wiki_totals.csv", ["year", "order", "act", "total_published"], totals)
    w("wiki_results.csv", ["year", "rank_label", "act", "order", "first_total", "final_order", "final_votes", "revival"], results)
    w("wiki_final.csv", ["year", "final_order", "act", "judge", "vote"], finals)
    print("scores", len(scores), "totals", len(totals), "results", len(results), "final", len(finals))


if __name__ == "__main__":
    main()
