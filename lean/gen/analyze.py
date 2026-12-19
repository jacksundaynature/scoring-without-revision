import json, ast, sys
from fractions import Fraction as Fr
import os
TH=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","theory")+"/"
def P1(ctx,th,k):
    if ctx==0: return Fr(1,4) if k==th else Fr(3,4)
    if k==th: return Fr(1,4) if k==0 else Fr(0)
    return Fr(1) if (k!=0 and k-1==th) else Fr(3,4)
def P1s(ctx,th,s):
    o=Fr(1)
    for k in range(4): o*= P1(ctx,th,k) if s[k] else 1-P1(ctx,th,k)
    return o
for R in (0,1):
  for e in ("00","10","01","11"):
    d=json.load(open(TH+f"cert_exact_R{R}_e{e}.json"))
    ub=[(ast.literal_eval(t),Fr(v)) for t,v in d["dual_ub"]]
    eq=[(ast.literal_eval(t),Fr(v)) for t,v in d["dual_eq"]]
    kinds={}
    for t,v in ub: kinds[t[0]]=kinds.get(t[0],0)+1
    Wt=-sum(v for t,v in ub if t[0]=="err")
    Wm={}
    for t,v in ub:
        if t[0] in("F_lo","F_hi"):
            key=(t[1], t[3]==t[2]); Wm[key]=Wm.get(key,0)+(v if t[0]=="F_lo" else -v)
    print(R,e,len(ub),kinds,"Wt",Wt,"Wm",{k:str(v) for k,v in Wm.items()}, "eqkinds",set(t[0] for t,_ in eq), "pos u", any(v>0 for _,v in ub))
