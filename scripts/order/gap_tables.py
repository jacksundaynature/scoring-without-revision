"""Markdown tables for section 12.11 from out_gap_swap.json (gap_swap.py).  usage: python3 gap_tables.py"""
import json
d = json.load(open("out_gap_swap.json"))
G = ["0.0", "0.1", "0.25", "0.5", "0.75", "1.0", "1.5", "2.0"]
short = {"R1, no low start (base set)": "R1, no low start", "R3 base (fitted theta)": "R3 base",
         "R0 + step eta=1.5 (anchor set; continuous)": "R0 + step 1.5", "R1 + step eta=1.5 (anchor set; gap-matched)": "R1 + step 1.5",
         "R3 + step eta=1.5 (anchor set)": "R3 + step 1.5", "R3 theta=0.5 + step eta=2 (anchor set; not rejected)": "R3 θ=0.5 + step 2",
         "HEAP-b (base set)": "HEAP-b", "R1 + step eta=1.5, sigma x0.7": "R1 + step 1.5, σ×0.7",
         "R1 + step eta=1.5, sigma x1.3": "R1 + step 1.5, σ×1.3", "R1 + step eta=1.5, tau=0.5": "R1 + step 1.5, τ=0.5"}
for pair, idx, name in (("1|10", 6, "S_rev"), ("1|10", 5, "S_adv"), ("3|4", 5, "S_adv"), ("5|6", 5, "S_adv")):
    print(f"\n{name}, (a,b)=({pair.replace('|', ',')})")
    print("| mechanism | " + " | ".join(G) + " |"); print("|---" * (len(G) + 1) + "|")
    for m, s in short.items():
        if pair != "1|10" and "×" in s or pair != "1|10" and "τ" in s: continue
        print(f"| {s} | " + " | ".join(f"{d[f'{m}|{D}|{pair}'][idx]:+.3f}" for D in G) + " |")
print("\npU(1,10), pD(1,10), pU(10,1) for selected mechanisms")
print("| mechanism | quantity | " + " | ".join(G) + " |"); print("|---" * (len(G) + 2) + "|")
for m in ["R1, no low start (base set)", "R3 base (fitted theta)", "R1 + step eta=1.5 (anchor set; gap-matched)", "R3 theta=0.5 + step eta=2 (anchor set; not rejected)", "HEAP-b (base set)"]:
    for lab, i in (("P(U adv), U first", 0), ("P(D adv), U first", 1), ("P(U adv), U last", 3)):
        print(f"| {short[m]} | {lab} | " + " | ".join(f"{d[f'{m}|{D}|1|10'][i]:.3f}" for D in G) + " |")
