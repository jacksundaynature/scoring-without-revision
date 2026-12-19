"""Exploration 3: second difference over a delta grid, R=0 and R=1."""
from fractions import Fraction as Fr
import mech4 as M4
def err(models, eps, delta, R):
    return M4.solve_float(M4.build(models, eps=eps, delta=delta, R=R))[1]
for bS, bW in ((Fr(3, 4), Fr(1, 4)), (Fr(2, 3), Fr(1, 3))):
    kap = Fr(1, 4)
    m0 = M4.Model(bS, bW, M4.none_shift)
    fams = {"contrast{0,+k}": [m0, M4.Model(bS, bW, M4.contrast(kap))],
            "lowstart{0,k}": [m0, M4.Model(bS, bW, M4.lowstart(kap))]}
    for fn, fam in fams.items():
        for eps in (None, Fr(1, 10)):
            for R in (0, 1):
                e00 = err([m0], eps, None, R); e10 = err(fam, eps, None, R)
                out = []
                for delta in (Fr(1, 5), Fr(1, 4), Fr(1, 3), Fr(1, 2), Fr(2, 3)):
                    e01 = err([m0], eps, delta, R); e11 = err(fam, eps, delta, R)
                    out.append(f"d={delta}: {e01:.4f}/{e11:.4f}/{e11-e10-e01+e00:+.5f}")
                print(f"b=({bS},{bW}) {fn} eps={eps} R={R} none {e00:.5f} order {e10:.5f} | " + " | ".join(out), flush=True)
