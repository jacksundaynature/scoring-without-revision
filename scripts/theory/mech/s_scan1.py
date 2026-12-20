"""Float exploration for M4s (strategic re-reviewer). Main parameters as M4: base 3/4,1/4, kappa=1/4, eps=1/10, delta=1/4."""
import time, sys
from fractions import Fraction as Fr
import mech4 as M4, mech4s as MS
bS,bW,kap,eps,delta=Fr(3,4),Fr(1,4),Fr(1,4),Fr(1,10),Fr(1,4)
def run(R, mode, lam, mu, k1=0, k2=0, restrict=None):
    m0=MS.ModelS(bS,bW,M4.none_shift); m1=MS.ModelS(bS,bW,M4.contrast(kap),k1=k1,k2=k2)
    v={}
    for name,fam,d,icm in (('e00',[m0],None,None),('e10',[m0,m1],None,None),('e01',[m0],delta,None),
                           ('e11',[m0,m1],delta,None),('eC0',[m0,m1],delta,[0])):
        L=MS.build_s(fam,eps,d,R=R,mode=mode,lam=lam,mu=mu,ic_models=icm,restrict=restrict)
        try: v[name]=M4.solve_float(L)[1]
        except AssertionError as e: v[name]=float('nan')
    d2=v['e11']-v['e10']-v['e01']+v['e00']
    print(f"R={R} mode={mode:6s} lam={str(lam):4s} mu={str(mu):4s} k1={str(k1):5s} k2={str(k2):5s} restr={restrict}: "
          f"e00 {v['e00']:.6f} e10 {v['e10']:.6f} e01 {v['e01']:.6f} e11 {v['e11']:.6f} eC0 {v['eC0']:.6f} "
          f"2nd {d2:+.6f} belief {v['e11']-v['eC0']:+.6f}", flush=True)
    return v
if __name__=="__main__":
    which=sys.argv[1]
    if which=="r1":
        for mode in ("honest","sep"):
            for lam in (0,Fr(1,4),Fr(1,2)):
                for mu in (0,Fr(1,8)):
                    if mode=="honest" and (lam or mu): continue
                    run(1,mode,lam,mu)
        for k1 in (0,kap,-kap):
            run(1,"honest",0,0,k1=k1)
            for lam in (0,Fr(1,2)):
                for mu in (0,Fr(1,8)):
                    run(1,"same",lam,mu,k1=k1)
    if which=="r2":
        for k2 in (0,kap,-kap):
            run(2,"honest",0,0,k2=k2)
            for lam,mu in ((0,0),(Fr(1,2),0),(0,Fr(1,8)),(Fr(1,2),Fr(1,8))):
                run(2,"sep",lam,mu,k2=k2)
