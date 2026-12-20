"""Report-independent mechanisms (x, y do not depend on the report) in the low-start fixed cell, and the posterior check."""
from fractions import Fraction as Fr
import mech4 as M4, phase as PH, exact as E
p, kap, d, eps = Fr(4,5), Fr(1,10), Fr(1,4), Fr(1,10)
ms = PH.family("low", p, kap)
def ri(L):
    r0 = M4.R4[0]
    for r in M4.R4[1:]:
        for dd in range(4):
            L.add_eq({L.idx[("x", r, dd)]: Fr(1), L.idx[("x", r0, dd)]: Fr(-1)}, 0, ("ri_x", r, dd))
            for c in range(4):
                for b in (0, 1):
                    L.add_eq({L.idx[("y", r, c, b, dd)]: Fr(1), L.idx[("y", r0, c, b, dd)]: Fr(-1)}, 0, ("ri_y", r, c, b, dd))
    return L
for key, L in (("ri_e00", ri(PH.build(ms[:1], eps, None, "fixed"))), ("ri_e11", ri(PH.build(ms, eps, d, "fixed")))):
    fval, up, lo, ns, na = E.exact_L(L, tag="low_p4o5_k1o10_d1o4_" + key, prefix="out_phase_cert_")
    print(key, up, float(up), up == lo)
m0, m1 = ms
diff = sum(1 for s in M4.R4 if [m0.Ps[t][s] / sum(m0.Ps[u][s] for u in M4.TH) for t in M4.TH] != [m1.Ps[t][s] / sum(m1.Ps[u][s] for u in M4.TH) for t in M4.TH])
print("reports with different posterior under c0 and low-start:", diff, "of 16")
