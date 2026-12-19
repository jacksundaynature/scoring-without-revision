"""Tables for Section 12.15 from out_runoff.json and out_runoff_rev.json (no simulation)."""
import json
d = json.load(open("out_runoff.json")); rv = json.load(open("out_runoff_rev.json"))
MECHS = ["R1", "R3 base", "R1 + step 1.5", "R3 theta=0.5 + step 2", "HEAP-b"]
DS = ["0", "1", "2", "3", "5", "7", "10", "inf"]
f = lambda x: f"{x:.3f}"
g = lambda x: f"{x:+.3f}"

print("## Table 12.15a. Scan over d, vote (a) with perception tie-break / vote (b); regime A")
for J in (7, 9):
    for m in ("R1", "R1 + step 1.5"):
        k = f"J={J} | A | {m}"; T = d[k]["T"]
        print(f"\n### J = {J}, {m}.  T: exact {f(T['exact'])}, P(true 3rd) {f(T['p3'])}, loss {f(T['loss'])}, D_adv {g(T['dadv'])}, "
              f"swap-3/4 change {f(T['s34'])} (margin<=1: {f(T['s34_g1'])}), random-pair change {f(T['srand'])}")
        print("| d | P(vote) | P(vote reverses 3rd/4th) | 1-vote share | exact top 3 (a / b) | loss (a / b) | D_adv (a / b) | swap-3/4 change, margin<=1 (a / b) | random-pair change (a / b) |")
        print("|---|---|---|---|---|---|---|---|---|")
        for dd in DS:
            a = d[k][f"V{dd} a-perc"]; b = d[k][f"V{dd} b"]
            print(f"| {dd.replace('inf','inf')} | {f(a['vote'])} | {f(a['over'])} / {f(b['over'])} | {f(a['one'])} / {f(b['one'])} | {f(a['exact'])} / {f(b['exact'])} | "
                  f"{f(a['loss'])} / {f(b['loss'])} | {g(a['dadv'])} / {g(b['dadv'])} | {f(a['s34_g1'])} / {f(b['s34_g1'])} | {f(a['srand'])} / {f(b['srand'])} |")

for J in (7, 9):
    print(f"\n## Table 12.15b (J = {J}). Exact top 3 / D_adv by mechanism, regime A (regime N in brackets for D_adv where it differs by > 0.01)")
    cols = [("T", "T"), ("V1 a-perc", "V1 (a)"), ("V1 b", "V1 (b)"), ("Vinf a-perc", "Vinf (a)"), ("Vinf a-rand", "Vinf (a, coin)"),
            ("Vinf b", "Vinf (b)"), ("Vinf b-mem", "Vinf (b, memory)"), ("Cinf c-a", "Cinf (a)"), ("Cinf c-b", "Cinf (b)")]
    print("| mechanism | " + " | ".join(c[1] for c in cols) + " | revision V1 (Sec. 12.6) | VK1 | VK2 |")
    print("|---|" + "---|" * (len(cols) + 3))
    for m in MECHS:
        k = f"J={J} | A | {m}"; kn = f"J={J} | N | {m}"
        cells = []
        for c, _ in cols:
            x = d[k][c]; xn = d[kn][c]
            s = f"{f(x['exact'])} / {g(x['dadv'])}"
            if abs(xn['dadv'] - x['dadv']) > 0.01: s += f" [{g(xn['dadv'])}]"
            cells.append(s)
        for r_ in ("V1", "VK1", "VK2"):
            x = rv[f"J={J} | A | {m} | {r_}"]; cells.append(f"{f(x['exact'])} / {g(x['dadv'])}")
        print(f"| {m} | " + " | ".join(cells) + " |")

print("\n## Table 12.15c. Order sensitivity: P(selected set changes) when the acts ranked 3rd and 4th by totals exchange positions, all contests / margin <= 1; random pair of positions. Regime A")
for J in (7, 9):
    print(f"\n### J = {J}")
    print("| mechanism | T | T: former 4th advances, margin<=1 | V1 (a) | V1 (b) | V3 (b) | Vinf (a) | Vinf (b) | Vinf (b, memory) | Cinf (b) |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    for m in MECHS:
        k = f"J={J} | A | {m}"
        cell = lambda c: f"{f(d[k][c]['s34'])} / {f(d[k][c]['s34_g1'])} / {f(d[k][c]['srand'])}"
        print(f"| {m} | {cell('T')} | {f(d[k]['T']['f4_g1'])} | {cell('V1 a-perc')} | {cell('V1 b')} | {cell('V3 b')} | {cell('Vinf a-perc')} | {cell('Vinf b')} | {cell('Vinf b-mem')} | {cell('Cinf c-b')} |")

print("\n## Table 12.15d. Votes: P(vote) / P(vote reverses the totals) / share of votes decided by one vote; vote (a), regime A, J = 7 | J = 9")
print("| mechanism | d=0 | d=1 | d=3 | d=10 | d=inf |")
print("|---|---|---|---|---|---|")
for m in MECHS:
    cells = []
    for dd in ("0", "1", "3", "10", "inf"):
        x7 = d[f"J=7 | A | {m}"][f"V{dd} a-perc"]; x9 = d[f"J=9 | A | {m}"][f"V{dd} a-perc"]
        cells.append(f"{f(x7['vote'])}/{f(x7['over'])}/{f(x7['one'])} &#124; {f(x9['vote'])}/{f(x9['over'])}/{f(x9['one'])}")
    print(f"| {m} | " + " | ".join(cells) + " |")

print("\n## Table 12.15e. Candidates widened (C_d) vs pair vote (V_d): exact top 3 / D_adv / P(vote reverses), J = 9, regime A")
print("| mechanism | d | V_d (a) | C_d (a) | V_d (b) | C_d (b) |")
print("|---|---|---|---|---|---|")
for m in MECHS:
    for dd in ("1", "3", "10", "inf"):
        k = f"J=9 | A | {m}"
        c = lambda n: f"{f(d[k][n]['exact'])} / {g(d[k][n]['dadv'])} / {f(d[k][n]['over'])}"
        print(f"| {m} | {dd} | {c('V'+dd+' a-perc')} | {c('C'+dd+' c-a')} | {c('V'+dd+' b')} | {c('C'+dd+' c-b')} |")

print("\n## Table 12.15g. Pi(1) / Pi(10) / P(true 3rd advances), regime A")
for J in (7, 9):
    print(f"\n### J = {J}")
    cols = ["T", "V1 a-perc", "V1 b", "V10 b", "Vinf a-perc", "Vinf b", "Cinf c-b"]
    print("| mechanism | " + " | ".join(cols) + " |")
    print("|---|" + "---|" * len(cols))
    for m in MECHS:
        k = f"J={J} | A | {m}"
        print(f"| {m} | " + " | ".join(f"{f(d[k][c]['pi1'])} / {f(d[k][c]['pi10'])} / {f(d[k][c]['p3'])}" for c in cols) + " |")

print("\n## Identities observed (max |difference| over all metrics and d)")
for J in (7, 9):
    for reg in ("N", "A"):
        for m in MECHS:
            k = f"J={J} | {reg} | {m}"
            diff = max(abs(d[k][f"V{dd} a-perc"][x] - d[k][f"V{dd} b"][x]) for dd in DS for x in d[k]["T"])
            s34 = max(d[k][c]["s34"] for c in d[k])
            print(f"{k}: max |vote (a) - vote (b)| = {diff:.4f}; max swap-3/4 change over all rules = {s34:.4f}")
print("\nN = 100000 contests per configuration (runoff.py, seed 2851501); revision columns from runoff_rev.py on the same draws.")
print("SE: exact top 3 about 0.0016, D_adv about 0.005 (unpaired); rules are compared on the same draws.")
