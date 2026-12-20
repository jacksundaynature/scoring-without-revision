"""Interim (BIC) vs dominant-strategy (DS) optima for binary signals, n=2, K=1 (Propositions A2, A3).
Exact rationals from the closed forms of binary_lp.py (which binary_lp.py checks against full LPs for J<=6).
Also records which vote counts the knapsack fills: in the grid it fills an initial segment k=0,1,... (most
lopsided counts first); it is not true that only k=0 is used. For J>6 these are evaluations of the proved
closed forms in exact arithmetic, not re-solved LPs.
Usage: python3 bic_table.py -> out_bic_table.txt"""
from fractions import Fraction as Fr
from math import comb
from binary_lp import ds_formula, bic_formula, none_formula

out = []
def pr(s): print(s); out.append(s)
pr("J q delta | unconstrained | BIC | DS | pivot pi_J(q) | knapsack support")
only0 = True; initseg = True
for J in list(range(1, 26)):
    for q in (Fr(3, 5), Fr(3, 4), Fr(9, 10)):
        for d in (Fr(1, 100), Fr(1, 20), Fr(1, 10), Fr(1, 4)):
            v, G0, g = bic_formula(J, q, d, True)
            if any(k != 0 for k in g): only0 = False
            ks = sorted(g)
            if ks != list(range(len(ks))) or any(g[k] != 1 for k in ks[:-1]): initseg = False
            if J in (1, 2, 3, 5, 7, 9, 15, 25):
                pr(f"{J} {q} {d} | {float(none_formula(J, q)):.6f} | {float(v):.6f} | {float(ds_formula(J, q, d)):.6f} | {float(G0):.6f} | {sorted(g)}")
pr(f"# for all J<=25, q in {{3/5,3/4,9/10}}, delta in {{1/100,1/20,1/10,1/4}}: knapsack uses only k=0: {only0}")
pr(f"# same grid: randomised counts form an initial segment 0..r with g_k=1 for k<r (most lopsided profiles first): {initseg}")
# closed form of the pivot for odd J
ok = all(bic_formula(J, q, Fr(2), True)[1] == comb(J - 1, (J - 1) // 2) * (q * (1 - q)) ** ((J - 1) // 2)
         for J in range(1, 26, 2) for q in (Fr(3, 5), Fr(3, 4), Fr(9, 10)))
pr(f"# pivot = C(J-1,(J-1)/2) (q(1-q))^((J-1)/2) for odd J<=25: {ok}")
open("out_bic_table.txt", "w").write("\n".join(out) + "\n")
