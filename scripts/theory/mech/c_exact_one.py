import time, sys
from fractions import Fraction as Fr
import mech4 as M4, mech4c as MC, exact as E
bS, bW, kap, eps, delta = Fr(3, 4), Fr(1, 4), Fr(1, 4), Fr(1, 10), Fr(1, 4)
m0 = MC.ModelC(bS, bW, M4.none_shift); m1 = MC.ModelC(bS, bW, M4.contrast(kap), rr_kappa=kap)
t0 = time.time()
L = MC.build_c([m0, m1], eps, delta, "A")
print("built", len(L.names), len(L.ub), len(L.eq), f"{time.time()-t0:.0f}s", flush=True)
fval, up, lo, ns, na = E.exact_L(L, tag="test", prefix="out_c_tmp_")
print(fval, up, lo, up == lo, ns, na, f"{time.time()-t0:.0f}s")
