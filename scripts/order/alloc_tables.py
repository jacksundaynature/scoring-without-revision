"""Tables for Section 12.16 from out_alloc.json (no simulation)."""
import json
D = json.load(open("out_alloc.json")); d = D["results"]; info = D["designs"]
MECHS = ["R1", "R3 base", "R1 + own step 1.5", "R1 + contest step 1.5", "R3 th.5 + own step 2", "R3 th.5 + contest step 2", "HEAP-b"]
AG = {"raw": "a", "centred": "b", "LS": "c", "Borda": "d", "BT": "e"}


def names(J0):
    s = {k.split(" | ")[2] for k in d if k.startswith(f"J0={J0} |")}
    return sorted(s, key=lambda x: (-int(x.split("r=")[1]), x))


print("## Designs (blocks of size r; M = 10 J0 / r judges; pair concurrence range for the balanced type)")
for k, v in info.items():
    print(f"- {k}: {v['type']}, lambda {v['lam_min']}..{v['lam_max']}")

for J0 in (9, 7):
    print(f"\n## Table 12.16b (J0 = {J0}). Exact top 3: raw mean / best aggregation (letter), regime N")
    print("| design | M | " + " | ".join(MECHS) + " |")
    print("|---|---|" + "---|" * len(MECHS))
    for nm in names(J0):
        r = int(nm.split("r=")[1]); cells = []
        for m in MECHS:
            aggs = {a: d[f"J0={J0} | {m} | {nm} | {a}"]["exact"] for a in AG if f"J0={J0} | {m} | {nm} | {a}" in d}
            b = max(aggs, key=aggs.get)
            cells.append(f"{aggs['raw']:.3f} / {aggs[b]:.3f} ({AG[b]})")
        print(f"| {nm} | {10*J0//r} | " + " | ".join(cells) + " |")

for J0 in (9, 7):
    print(f"\n## Table 12.16c (J0 = {J0}). Position effect: D_adv / Pi(1) / Pi(10), raw mean (LS in brackets: D_adv)")
    ms = ["R1", "R1 + own step 1.5", "R1 + contest step 1.5", "R3 th.5 + own step 2", "HEAP-b"]
    print("| design | " + " | ".join(ms) + " |")
    print("|---|" + "---|" * len(ms))
    for nm in names(J0):
        cells = []
        for m in ms:
            v = d[f"J0={J0} | {m} | {nm} | raw"]; s = f"{v['dadv']:+.3f} / {v['pi1']:.3f} / {v['pi10']:.3f}"
            kl = f"J0={J0} | {m} | {nm} | LS"
            if kl in d: s += f" [{d[kl]['dadv']:+.3f}]"
            cells.append(s)
        print(f"| {nm} | " + " | ".join(cells) + " |")

print("\n## Table 12.16d. All aggregations, J0 = 9: exact top 3 / D_adv")
for m in MECHS:
    print(f"\n### {m}")
    print("| design | (a) raw | (b) centred | (c) LS | (d) Borda | (e) BT | loss (a) | P(true top-3 act adv.) (a) | tie at cut (a) |")
    print("|---|---|---|---|---|---|---|---|---|")
    for nm in names(9):
        cells = []
        for a in AG:
            k = f"J0=9 | {m} | {nm} | {a}"
            cells.append(f"{d[k]['exact']:.3f} / {d[k]['dadv']:+.3f}" if k in d else "–")
        v = d[f"J0=9 | {m} | {nm} | raw"]
        print(f"| {nm} | " + " | ".join(cells) + f" | {v['loss']:.3f} | {v['top3adv']:.3f} | {v['tie']:.3f} |")
print("\nN = 40000 contests per cell (alloc.py, seed 2851601); SE of exact top 3 about 0.0025, of D_adv about 0.01;"
      " all designs and aggregations share the quality draws q, c, u.")
