"""Exact value of the 'robustness-only' problem E(C, {c0}): error worst-case over {none, contrast},
(I) imposed only under the no-effect model, (F) under both.  Main instance, R=0 and R=1."""
from fractions import Fraction as Fr
import mech4 as M4, exact as E
bS, bW, kap, eps, delta = Fr(3, 4), Fr(1, 4), Fr(1, 4), Fr(1, 10), Fr(1, 4)
m0 = M4.Model(bS, bW, M4.none_shift); m1 = M4.Model(bS, bW, M4.contrast(kap))
for R in (0, 1):
    fval, up, lo, ns, na = E.exact_opt([m0, m1], eps, delta, R, tag=f"R{R}_eC0", ic_models=[0])
    print(f"R={R} E(C,{{c0}}): float {fval:.12f} exact {up} dual {lo} equal {up == lo}")
