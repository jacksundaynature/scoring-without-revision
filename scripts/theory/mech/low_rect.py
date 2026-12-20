"""Check of the referee's low-start fixed-class result (p=4/5, eps=1/10):
e01 = E(C,{c0}) = e11 = 3/5 - (3477/9125) delta for 0<=kappa<=1/5, 0<=delta<=1/2.
(1) the certified c0 dual at delta=1/4, re-evaluated as an affine function of delta (dual feasibility does not
    depend on delta) -> lower bound; (2) an exact optimal mechanism of the robust problem at delta=1/2 for the family
    {c0, low_{1/5}}; its constraints and errors are re-evaluated exactly at kappa=0 and 1/5 (affinity in kappa gives
    the interval); (3) the report-independent mechanism at delta=0 (error 3/5) evaluated exactly."""
import json
from fractions import Fraction as Fr
import mech4 as M4, phase as PH, certify as C, exact as E
p, eps = Fr(4, 5), Fr(1, 10)
# (1) lower bound
L = PH.build(PH.family("low", p, Fr(1, 10))[:1], eps, Fr(1, 4), "fixed")
cert = json.load(open("out_phase_cert_low_p4o5_k1o10_d1o4_fixed_e01.json"))
ub_idx = {str(tag): i for i, (_, _, tag) in enumerate(L.ub)}
eq_idx = {str(tag): i for i, (_, _, tag) in enumerate(L.eq)}
u = [Fr(0)] * len(L.ub); v = [Fr(0)] * len(L.eq)
for t, a in cert["dual_ub"]: u[ub_idx[t]] = Fr(a)
for t, a in cert["dual_eq"]: v[eq_idx[t]] = Fr(a)
lo = C.check_dual(L, u, v)
const = L.const + sum(L.eq[i][1] * v[i] for i in range(len(L.eq)))
slope = Fr(0)
for i, (row, rhs, tag) in enumerate(L.ub):
    if u[i] == 0: continue
    if tag[0] in ("I+", "I-"):
        Ps = rhs / Fr(1, 4)                      # rhs = delta * Ps
        slope += u[i] * Ps
    else:
        const += u[i] * rhs
print("dual value at delta=1/4:", lo, "; lower bound as function of delta:", const, "+", slope, "* delta")
print("matches 3/5 - 3477/9125 delta:", const == Fr(3, 5) and slope == -Fr(3477, 9125))
# (2) robust optimum at delta=1/2, kappa=1/5
fam = PH.family("low", p, Fr(1, 5))
L2 = PH.build(fam, eps, Fr(1, 2), "fixed")
fval, up, lo2, ns, na = E.exact_L(L2, tag="low_p4o5_k1o5_d1o2_fixed_e11", prefix="out_phase_cert_")
print("robust optimum at delta=1/2, kappa=1/5:", up, "primal==dual", up == lo2, "; target 7473/18250:", up == Fr(7473, 18250))
cj = json.load(open("out_phase_cert_low_p4o5_k1o5_d1o2_fixed_e11.json"))
X = {}
for name, a in cj["primal"]:
    X[name] = Fr(a)
def mech_val(name): return X.get(name, Fr(0))
# re-evaluate the mechanism under kappa = 0 and 1/5 in the LP of each single model (feasibility, error)
for kap in (Fr(0), Fr(1, 5)):
    ms = [PH.family("low", p, kap)[1]] if kap else PH.family("low", p, Fr(1, 5))[:1]
    Lk = PH.build(ms, eps, Fr(1, 2), "fixed")
    x = [Fr(0)] * len(Lk.names)
    for j, nm in enumerate(Lk.names):
        if nm[0] in ("x", "y"): x[j] = mech_val(str(nm))
    # error and band variables: set t = error, bands = min pass probability etc. -> solve the tiny remaining LP exactly
    fixed = {j: x[j] for j, nm in enumerate(Lk.names) if nm[0] in ("x", "y")}
    for j, a in fixed.items():
        Lk.add_eq({j: Fr(1)}, a, ("fix", j))
    fv, upk, lok, _, _ = E.exact_L(Lk)
    print(f"mechanism evaluated under kappa={kap}: least feasible error bound {upk} (exact, primal==dual {upk == lok})")
# (3) the report-independent mechanism at delta = 0: re-review a uniform act c; bit 0 -> drop c; bit 1 -> drop a
#     uniform other act.  Fixed in the delta=0 LP under kappa=0 and 1/5; the LP then only computes its error.
for kap in (Fr(0), Fr(1, 5)):
    ms = [PH.family("low", p, kap)[1]] if kap else PH.family("low", p, Fr(1, 5))[:1]
    Lk = PH.build(ms, eps, Fr(0), "fixed")
    for j, nm in enumerate(Lk.names):
        if nm[0] == "x": a = Fr(0)
        elif nm[0] == "y":
            _, r, c, b, d = nm
            a = (Fr(1, 4) if d == c else Fr(0)) if b == 0 else (Fr(0) if d == c else Fr(1, 12))
        else: continue
        Lk.add_eq({j: Fr(1)}, a, ("fix", j))
    fv, upk, lok, _, _ = E.exact_L(Lk)
    print(f"delta=0 report-independent mechanism under kappa={kap}: error {upk} (primal==dual {upk == lok})")
