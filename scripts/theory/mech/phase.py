"""Task 2: sign of the second difference in M4 over a parameter grid (floating point, HiGHS).
Families: contrast {c0, c_kappa}, sym {c0, c_kappa, c_-kappa}, low {c0, lowstart_kappa}, assim {c0, c_-kappa} (added later).
Classes: R0 (no re-review), fixed (R=1, report-independent assignment), gen (R=1, general).
Values per cell: e00, e10, e01, e11, eC0 = E(C,{c0}); second difference and belief / robustness terms.
Usage: python3 phase.py grid > out_phase_grid.txt"""
import sys, json, itertools
from fractions import Fraction as Fr
import mech4 as M4


def add_fixed(L):
    r0 = M4.R4[0]
    for r in M4.R4[1:]:
        for c in range(4):
            row = {}
            for d in range(4):
                row[L.idx[("y", r, c, 0, d)]] = row.get(L.idx[("y", r, c, 0, d)], 0) + Fr(1)
                row[L.idx[("y", r0, c, 0, d)]] = row.get(L.idx[("y", r0, c, 0, d)], 0) - Fr(1)
            L.add_eq(row, 0, ("fixed", r, c))
    return L


def build(models, eps, delta, cls, ic_models=None):
    R = 0 if cls == "R0" else 1
    L = M4.build(models, eps=eps, delta=delta, R=R, ic_models=ic_models)
    if cls == "fixed": add_fixed(L)
    return L


def family(name, p, kap):
    bS, bW = Fr(p), 1 - Fr(p)
    m0 = M4.Model(bS, bW, M4.none_shift)
    if name == "contrast": return [m0, M4.Model(bS, bW, M4.contrast(kap))]
    if name == "sym": return [m0, M4.Model(bS, bW, M4.contrast(kap)), M4.Model(bS, bW, M4.contrast(-Fr(kap)))]
    if name == "low": return [m0, M4.Model(bS, bW, M4.lowstart(kap))]
    if name == "assim": return [m0, M4.Model(bS, bW, M4.contrast(-Fr(kap)))]
    raise ValueError(name)


def cell(fam, p, kap, eps, delta, cls, cache):
    ms = family(fam, p, kap)
    key0 = (p, eps, delta, cls)
    if key0 not in cache:
        cache[key0] = (M4.solve_float(build(ms[:1], eps, None, cls))[1], M4.solve_float(build(ms[:1], eps, delta, cls))[1])
    e00, e01 = cache[key0]
    e10 = M4.solve_float(build(ms, eps, None, cls))[1]
    e11 = M4.solve_float(build(ms, eps, delta, cls))[1]
    eC0 = M4.solve_float(build(ms, eps, delta, cls, ic_models=[0]))[1]
    return dict(e00=e00, e10=e10, e01=e01, e11=e11, eC0=eC0, d2=e11 - e10 - e01 + e00,
                belief=e11 - eC0, robust=eC0 - e01, order=e10 - e00)


if __name__ == "__main__":
    eps = Fr(1, 10)
    ps = [Fr(2, 3), Fr(3, 4), Fr(4, 5)]
    ts = [Fr(1, 4), Fr(1, 2), Fr(1)]             # kappa = t * (1 - p)
    deltas = [Fr(1, 10), Fr(1, 4), Fr(1, 2)]
    cache = {}
    out = []
    fams = sys.argv[1].split(",") if len(sys.argv) > 1 else ["contrast", "sym", "low"]
    outname = sys.argv[2] if len(sys.argv) > 2 else "out_phase_grid.json"
    for fam in fams:
        for p in ps:
            for t in ts:
                kap = t * (1 - p)
                for delta in deltas:
                    for cls in ("R0", "fixed", "gen"):
                        v = cell(fam, p, kap, eps, delta, cls, cache)
                        rec = dict(fam=fam, p=str(p), kappa=str(kap), delta=str(delta), cls=cls, **v)
                        out.append(rec)
                        print(f"{fam:8s} p={str(p):4s} kappa={str(kap):5s} delta={str(delta):4s} {cls:5s} "
                              + " ".join(f"{k} {v[k]:+.6f}" for k in ("e00", "e10", "e01", "e11", "d2", "belief", "robust", "order")),
                              flush=True)
    json.dump(out, open(outname, "w"), indent=0)
