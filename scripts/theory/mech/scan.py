"""Exploration: minimal error under (F, eps) and (I, delta), order effect on/off, strategic constraint on/off."""
import sys, time
from fractions import Fraction as Fr
import mech4 as M4

def err(model, eps, delta, R):
    return M4.solve_float(M4.build(model, eps=eps, delta=delta, R=R))[1]

for name, mk in (("contrast", M4.contrast), ("lowstart", M4.lowstart)):
    for kap in (Fr(1, 8), Fr(1, 4)):
        for bS, bW in ((Fr(3, 4), Fr(1, 4)), (Fr(2, 3), Fr(1, 3))):
            if name == "contrast" and (bW - kap < 0 or bS + kap > 1): continue
            m0 = M4.Model(bS, bW, M4.none_shift); m1 = M4.Model(bS, bW, mk(kap))
            for R in (0, 1):
                for eps in (Fr(0), Fr(1, 20)):
                    for delta in (Fr(1, 20), Fr(1, 10), Fr(1, 5)):
                        e00 = err(m0, eps, None, R); e10 = err(m1, eps, None, R)
                        e01 = err(m0, eps, delta, R); e11 = err(m1, eps, delta, R)
                        print(f"{name} k={kap} b=({bS},{bW}) R={R} eps={eps} delta={delta}: "
                              f"none {e00:.5f} order {e10:.5f} strat {e01:.5f} both {e11:.5f} "
                              f"interaction {e11-e10-e01+e00:+.5f}", flush=True)
