#!/usr/bin/env python3
"""Tables from out/data_exact.csv: per contest (year) and counts per rule.  No judge or act appears.
Entries are failure thresholds tau = smallest number of rewritten (or erased) judges that changes the outcome;
the profile-specific correction radius is tau - 1 (ANS-294 (2)).  Baseline status of the reference per rule:
'differs' (an outsider is already sure: tau_B = tau_R = 0) or 'tie' (sure set is a proper subset: tau_R = 0, tau_B literal).
usage: python3 data_tables.py > out/data_tables.md"""
import csv, collections

R = list(csv.DictReader(open("out/data_exact.csv", encoding="utf-8")))


def kem(r, pre=""):
    lo, up = r[f"kemeny|{pre}lower"], r[f"kemeny|{pre}upper"]
    if lo == "undef": return "undef"
    return lo if lo == up else f"{lo}–{up}"


cols = [("sum (B) 0–100", "sum_official|0-100"), ("sum (B) contest range", "sum_official|contest"),
        ("sum (B) own range", "sum_official|judge"), ("sum (R) 0–100", "sum_official|R0-100"),
        ("trimmed (B)", "trimmed_1|0-100"), ("trimmed (R)", "trimmed_1|R0-100"),
        ("median (B)", "median_MJ|0-100"), ("median (R)", "median_MJ|R0-100"),
        ("Borda (B)", "borda|any"), ("Borda (R)", "borda|Rany"),
        ("Copeland (B)", "copeland|any"), ("Copeland (R)", "copeland|Rany")]
for ref in ("published", "own"):
    rows = [r for r in R if r["ref"] == ref]
    print(f"\n### Reference set: {ref}\n")
    print("| year | J | K | " + " | ".join(c for c, _ in cols) + " | Kemeny (B) | Kemeny (R) | erasures: sum | median | Copeland |")
    print("|" + "---|" * (3 + len(cols) + 5))
    for r in rows:
        print(f"| {r['year']} | {r['J']} | {r['K']} | " + " | ".join(r[k] for _, k in cols) +
              f" | {kem(r)} | {kem(r, 'R')} | {r['sum_official|erase']} | {r['median_MJ|erase']} | {r['copeland|erase']} |")
    print("\nBaseline status (rule: contests with status):")
    for rule in ("sum_official", "trimmed_1", "median_MJ", "borda", "copeland", "kemeny"):
        c = collections.Counter(r[f"{rule}|base"] for r in rows)
        print(f"- {rule}: " + ", ".join(f"{k}: {c[k]}" for k in sorted(c)))
    print("\nProfile radius (R) = tau_R - 1 over contests whose baseline matches (value: number of contests):")
    for c, k in [("sum 0-100", "sum_official|R0-100"), ("sum contest range", "sum_official|Rcontest"),
                 ("trimmed", "trimmed_1|R0-100"), ("median", "median_MJ|R0-100"), ("Borda", "borda|Rany"),
                 ("Copeland", "copeland|Rany"), ("Kemeny", "kemeny|Rupper")]:
        rule = k.split("|")[0]
        vals = [int(r[k]) - 1 for r in rows if r[f"{rule}|base"] == "match" and r[k] not in ("undef",) and not r[k].startswith(">")]
        cnt = collections.Counter(vals)
        print(f"- {c}: " + ", ".join(f"{v}: {cnt[v]}" for v in sorted(cnt)) + f" (of {len(vals)})")
    print("\nCounts of tau over the 21 contests (value: number of contests):\n")
    for c, k in cols + [("Kemeny (B)", None), ("Kemeny (R)", None),
                        ("erasures sum", "sum_official|erase"), ("erasures trimmed", "trimmed_1|erase"),
                        ("erasures median", "median_MJ|erase"), ("erasures Borda", "borda|erase"),
                        ("erasures Copeland", "copeland|erase"), ("erasures Kemeny", "kemeny|erase")]:
        if k is None:
            vals = [kem(r, "" if "(B)" in c else "R") for r in rows]
        else:
            vals = [r[k] for r in rows]
        cnt = collections.Counter(vals)
        print(f"- {c}: " + ", ".join(f"{v}: {cnt[v]}" for v in sorted(cnt, key=str)))
