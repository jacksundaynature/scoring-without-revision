"""Closed forms at R=0 under c0 (Proposition P.3) and comparison with the grid / exact values."""
import json, sympy as sp
from fractions import Fraction as Fr
p, dl = sp.symbols('p delta', positive=True)
H = lambda m: p**(5-m)*(1-p)**(m-1)      # P_a(r) when r_a = 0 and r has m zeros
Lw = lambda m: p**(3-m)*(1-p)**(m+1)     # P_a(r) when r_a = 1 and r has m zeros
def s(j):
    return sp.expand(sum(sp.binomial(4,m)*(H(m) if j<=m else Lw(m)) for m in range(5)))
S=[sp.Integer(0)]
for j in range(1,5): S.append(sp.expand(S[-1]+s(j)))
print("s_j(p):"); [print(f"  s_{j} =", sp.factor(s(j))) for j in range(1,5)]
print("check S_4 = 4:", sp.simplify(S[4]-4))
print("e00(p) = 1 - s_1/4 =", sp.factor(1-s(1)/4))
def e01(pv, dv):
    best=None
    ks=[k for k in range(5) if k*dv<=1]
    if 1/dv<4: ks.append(1/dv)
    for k in ks:
        kf=int(k) if k==int(k) else None
        if kf is not None: Sk=S[kf].subs(p,pv)
        else:
            j=int(k); Sk=S[j].subs(p,pv)+(k-j)*s(j+1).subs(p,pv)
        g=(1-k*dv)/4+dv*Sk/4
        if best is None or g>best[0]: best=(sp.nsimplify(g),k)
    return 1-best[0], best[1]
d=json.load(open('out_phase_grid.json'))
for pv in (Fr(2,3),Fr(3,4),Fr(4,5)):
    for dv in (Fr(1,10),Fr(1,4),Fr(1,2)):
        v,k=e01(sp.Rational(pv.numerator,pv.denominator),sp.Rational(dv.numerator,dv.denominator))
        e00=(1-s(1)/4).subs(p,sp.Rational(pv.numerator,pv.denominator))
        g=[r for r in d if r['cls']=='R0' and r['fam']=='contrast' and r['p']==str(pv) and r['delta']==str(dv)][0]
        print(f"p={pv} delta={dv}: e00 {e00} ({float(e00):.6f}, grid {g['e00']:.6f})  e01 {v} ({float(v):.6f}, grid {g['e01']:.6f}) argmax k={k}")
