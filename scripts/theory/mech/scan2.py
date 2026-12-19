"""Exploration 2: order effect unknown within a family (minimax over context models)."""
from fractions import Fraction as Fr
import mech4 as M4

def err(models, eps, delta, R):
    return M4.solve_float(M4.build(models, eps=eps, delta=delta, R=R))[1]

def assim(k):
    return M4.contrast(-Fr(k))

for bS, bW in ((Fr(3, 4), Fr(1, 4)), (Fr(2, 3), Fr(1, 3))):
    for kap in (Fr(1, 8), Fr(1, 4)):
        m0 = M4.Model(bS, bW, M4.none_shift)
        fams = {"contrast{0,+k}": [m0, M4.Model(bS, bW, M4.contrast(kap))],
                "contrast{-k,0,+k}": [m0, M4.Model(bS, bW, M4.contrast(kap)), M4.Model(bS, bW, assim(kap))],
                "lowstart{0,k}": [m0, M4.Model(bS, bW, M4.lowstart(kap))]}
        for fn, fam in fams.items():
            try:
                fam = [m for m in fam]
            except AssertionError:
                continue
            for R in (0, 1):
                for eps in (Fr(1, 20), None):
                    for delta in (Fr(1, 10), Fr(1, 5)):
                        e00 = err([m0], eps, None, R); e10 = err(fam, eps, None, R)
                        e01 = err([m0], eps, delta, R); e11 = err(fam, eps, delta, R)
                        print(f"b=({bS},{bW}) k={kap} {fn} R={R} eps={eps} delta={delta}: none {e00:.5f} order {e10:.5f} "
                              f"strat {e01:.5f} both {e11:.5f} inter {e11-e10-e01+e00:+.5f}", flush=True)
