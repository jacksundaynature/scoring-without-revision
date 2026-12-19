"""Summary rows (Pi(1), Pi(10), P3/P4 at 1 and 10, D_adv, D_acc, exact top 3) from an experiments output.
usage: python3 summ.py out_exp_X.txt"""
import re, sys
txt = open(sys.argv[1]).read()
print("| configuration | Pi(1) | Pi(10) | P3(1) | P3(10) | P4(1) | P4(10) | D_adv | D_acc | exact top 3 |")
for blk in txt.split("### ")[1:]:
    lines = blk.split("\n"); name = lines[0]
    if name.startswith("Paired"): continue
    row = lambda lab: [x.strip() for x in next(l for l in lines if l.startswith(f"| {lab} |")).split("|")[1:-1]]
    p3, p4, pi = row("P_3"), row("P_4"), row("Pi")
    d3 = float(p3[10].split()[0]) - float(p3[1].split()[0]); d4 = float(p4[10].split()[0]) - float(p4[1].split()[0])
    m = re.search(r"exact top 3 = ([\d.]+)", blk)
    print(f"| {name} | {pi[1]} | {pi[10]} | {p3[1]} | {p3[10]} | {p4[1]} | {p4[10]} | {(d3+d4)/2:+.3f} | {(d3-d4)/2:+.3f} | {m.group(1)} |")
