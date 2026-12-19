"""M4c sign check of the amplification term (floating point): change of the second difference when the
second re-review carries a context of size k2 (contrast k2>0, assimilation k2<0), class A and NS."""
from fractions import Fraction as Fr
import mech4 as M4, mech4c as MC
bS, bW, kap, eps = Fr(3, 4), Fr(1, 4), Fr(1, 4), Fr(1, 10)
m0 = MC.ModelC(bS, bW, M4.none_shift)
def v(L): return M4.solve_float(L)[1]
for cls in ("A", "NS"):
    e00 = v(MC.build_c([m0], eps, None, cls))
    for delta in (Fr(1, 5), Fr(1, 3), Fr(1, 2)):
        e01 = v(MC.build_c([m0], eps, delta, cls))
        d2 = {}
        for k2 in (Fr(0), Fr(1, 8), Fr(1, 4), Fr(-1, 8), Fr(-1, 4)):
            m1 = MC.ModelC(bS, bW, M4.contrast(kap), rr_kappa=k2)
            d2[k2] = v(MC.build_c([m0, m1], eps, delta, cls)) - v(MC.build_c([m0, m1], eps, None, cls)) - e01 + e00
        print(f"class {cls} delta={delta}: second difference by k2: " +
              "  ".join(f"{k}:{d:+.5f}" for k, d in d2.items()) +
              " | amplification (k2 - 0): " + "  ".join(f"{k}:{d2[k]-d2[Fr(0)]:+.5f}" for k in d2 if k != 0), flush=True)
