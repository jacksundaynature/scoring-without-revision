"""Small-kappa behaviour of the second difference, exact (primal = dual) values.
p=3/4, eps=1/10, delta=1/4; families contrast {c0,c_k}, assim {c0,c_-k} (weak assimilation), sym {c0,c_k,c_-k};
classes R0, fixed, gen; kappa = 1/4, 1/8, ..., 1/256.  -> out_phase_small.txt, out_phase_small.json"""
import json, sys
from fractions import Fraction as Fr
import phase as PH, exact as E
p, eps, d = Fr(3, 4), Fr(1, 10), Fr(1, 4)
fams = sys.argv[1].split(",") if len(sys.argv) > 1 else ["contrast", "assim", "sym"]
kaps = [Fr(1, 2 ** j) for j in range(2, 9)]
base = {}
import os
res = json.load(open("out_phase_small.json")) if os.path.exists("out_phase_small.json") else {}
FAIL = []
def ex(L):
    """exact value; extra solver/tolerance retries (local to this script); None if every attempt fails."""
    try:
        fval, up, lo, ns, na = E.exact_L(L)
        assert up == lo
        return up
    except (AssertionError, ValueError):
        pass
    for method in ("highs-ds", "highs-ipm", "highs"):
        for tol in (1e-12, 1e-10, 1e-8, 1e-6, 1e-5):
            try:
                fval, up, lo, ns, na = E._exact_L(L, tol, None, "", method)
                if up == lo: return up
            except (AssertionError, ValueError):
                pass
    FAIL.append(1)
    return None
for cls in ("R0", "fixed", "gen"):
    m0 = PH.family("contrast", p, Fr(1, 4))[:1]
    base[cls] = (ex(PH.build(m0, eps, None, cls)), ex(PH.build(m0, eps, d, cls)))
with open("out_phase_small.txt", "a") as out:
    for fam in fams:
        for cls in ("R0", "fixed", "gen"):
            e00, e01 = base[cls]
            for k in kaps:
                if f"{fam}|{cls}|{k}" in res: continue
                ms = PH.family(fam, p, k)
                e10 = ex(PH.build(ms, eps, None, cls)); e11 = ex(PH.build(ms, eps, d, cls))
                eC0 = ex(PH.build(ms, eps, d, cls, ic_models=[0]))
                if None in (e10, e11, eC0):
                    import mech4 as M4
                    fl = [M4.solve_float(PH.build(ms, eps, dd, cls, ic_models=icm))[1] for dd, icm in ((None, None), (d, None), (d, [0]))]
                    line = f"{fam:8s} {cls:5s} kappa={str(k):6s} EXACT FAILED; float d2={fl[1]-fl[0]-float(e01)+float(e00):+.10f} belief={fl[1]-fl[2]:+.10f}"
                    res[f"{fam}|{cls}|{k}"] = dict(failed=True, d2_float=fl[1]-fl[0]-float(e01)+float(e00))
                    print(line, flush=True); out.write(line + "\n"); out.flush()
                    json.dump(res, open("out_phase_small.json", "w"), indent=0)
                    continue
                d2 = e11 - e10 - e01 + e00
                rec = dict(d2=str(d2), belief=str(e11 - eC0), robust=str(eC0 - e01), order=str(e10 - e00))
                res[f"{fam}|{cls}|{k}"] = rec
                line = (f"{fam:8s} {cls:5s} kappa={str(k):6s} d2={float(d2):+.10f} belief={float(e11-eC0):+.10f} "
                        f"robust={float(eC0-e01):+.10f} order={float(e10-e00):+.10f}  exact d2={d2}")
                print(line, flush=True); out.write(line + "\n"); out.flush()
                json.dump(res, open("out_phase_small.json", "w"), indent=0)
